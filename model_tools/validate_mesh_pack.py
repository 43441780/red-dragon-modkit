"""Calibrated structural validator for MESH packs.

The validator is *calibrated*: every check is first run against a known-good pack
(the shipped original) and only checks that PASS there are enforced on the candidate.
That way the format quirks which are legal in the shipped data (zero-count
multi-material records, subpart records that point at buffers we do not model, ...)
do not produce false positives.

    python tools\\validate_mesh_pack.py <reference.spk|.dat> <candidate.spk|.dat>

Exit code 0 when the candidate satisfies every invariant the reference satisfies.
"""
import os
import struct
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import edat
import spk_dict
import spkmesh

STREAMS = ("Index1DBufferStreams", "Vertex1DBufferStreams")


def load(path, member=None):
    """Return pack bytes: a raw .spk, or one member of a .dat archive."""
    with open(path, "rb") as f:
        head = f.read(8)
    if head[:4] == b"MESH":
        with open(path, "rb") as f:
            return f.read()
    member = member or "mesh_all.spk"
    c = edat.EdatContainer(path)
    e = [x for x in c.files if x.path.lower().endswith(member)][0]
    return c.read(e)


class Pack(object):
    def __init__(self, data):
        self.d = data
        self.spk = spkmesh.Spk(data=data)
        self.off, self.size, self.count = self.spk.sections["Dictionary"]
        self.nodes = spk_dict.parse(data, self.off, self.size)
        self.mesh_nodes = [n for n in self.nodes if n.group == 0]
        self.dir_nodes = [n for n in self.nodes if n.group != 0]
        # node extents measured from the linear stream
        self.own_end = []
        for n in self.nodes:
            self.own_end.append(n.start + len(n.raw))
        # last node of every node's linear subtree
        self.sub_end = list(self.own_end)
        for i in range(len(self.nodes) - 1, -1, -1):
            j = i + 1
            while j < len(self.nodes) and self.nodes[j].depth > self.nodes[i].depth:
                self.sub_end[i] = self.own_end[j]
                j += 1
        # parent index of every node (nearest preceding node of smaller depth)
        self.parent = [-1] * len(self.nodes)
        stack = []
        for i, n in enumerate(self.nodes):
            while stack and self.nodes[stack[-1]].depth >= n.depth:
                stack.pop()
            if stack:
                self.parent[i] = stack[-1]
            if n.group != 0:
                stack.append(i)
        self.mm = self.spk.multi
        self.single = self.spk.single


def checks(p):
    """Return {name: (ok, detail)} for every invariant this pack should satisfy."""
    out = {}
    d = p.d
    s = p.spk
    n = len(p.nodes)
    meshes = len(p.mesh_nodes)

    out["file_size_field"] = (
        struct.unpack_from("<I", d, 12)[0] == len(d),
        "field %d actual %d" % (struct.unpack_from("<I", d, 12)[0], len(d)))
    ho, hs, co, cs = struct.unpack_from("<IIII", d, 32)
    out["header_size_eq_content_offset"] = (hs == co, "%d vs %d" % (hs, co))

    # sections inside the file and not overlapping (the shipped pack stores them in a
    # different order than the section table, so sort by offset instead of by name)
    spans = sorted((s.sections[nm][0], s.sections[nm][1], nm) for nm in spkmesh.NAMES)
    order_ok, prev_end, detail = True, 0, []
    for o, sz, nm in spans:
        if o < prev_end:
            order_ok = False
            detail.append("%s@%d overlaps previous end %d" % (nm, o, prev_end))
        if o + sz > len(d):
            order_ok = False
            detail.append("%s runs past eof" % nm)
        prev_end = max(prev_end, o + sz)
    out["sections_ordered_and_inside_file"] = (order_ok, "; ".join(detail) or "ok")

    # every section offset sits on the same 4-byte residue (checked against the
    # reference in compare(); here we only record the residues)
    out["_section_residues"] = (
        True, tuple(s.sections[nm][0] % 4 for nm in spkmesh.NAMES))

    # dictionary section length == parsed extent
    out["dict_section_size_eq_extent"] = (
        p.own_end[-1] == p.off + p.size,
        "parsed end %d, off+size %d" % (p.own_end[-1], p.off + p.size))

    # three counts agree
    out["mesh_counts_agree"] = (
        s.mesh_count == p.count == meshes,
        "header %d, dict count %d, nodes %d" % (s.mesh_count, p.count, meshes))

    # ---- directory extents -------------------------------------------------
    # Every directory must declare exactly its own subtree: an entry_size of 0 means
    # "up to the parent's end" (the root means "up to the end of the section"), so the
    # effective end is resolved down the parent chain first.
    section_end = p.off + p.size
    eff = [None] * n
    bad_dirs = []
    for i, nd in enumerate(p.nodes):
        if nd.group == 0:
            eff[i] = p.own_end[i]
            continue
        if nd.entry_size:
            eff[i] = nd.start + nd.entry_size
        else:
            par = p.parent[i]
            eff[i] = eff[par] if par >= 0 else section_end
        want = p.sub_end[i]
        if eff[i] != want:
            bad_dirs.append((nd.name, nd.start, "declared end %d != subtree end %d"
                             % (eff[i], want)))
    out["dir_extents_cover_subtrees"] = (
        not bad_dirs, "%d bad: %s" % (len(bad_dirs), bad_dirs[:4]) if bad_dirs else "ok")

    # a mesh node's entry_size is either 0 or its own length (the shipped pack uses
    # both forms, so a strict equality check would reject the reference itself)
    bad_leaf = [(m.name, m.start, m.entry_size, len(m.raw))
                for m in p.mesh_nodes if m.entry_size not in (0, len(m.raw))]
    out["mesh_entry_size_zero_or_len"] = (
        not bad_leaf, "%d bad: %s" % (len(bad_leaf), bad_leaf[:4]) if bad_leaf else "ok")

    # ---- header tail fields (+176..+220) ---------------------------------
    # Of the 12 u32s after the section table, four are absolute offsets into the pack
    # (+176, +188, +196, +208) and the rest are sizes / counts.  Proof that +200 is a
    # size and not an offset: it has the same value in the ~150 MB mesh pack and in the
    # ~21 MB skeleton pack of the same level, and +208 == +196 + +200 in all eight
    # shipped packs.  Shifting it corrupts the identity.
    tail = [struct.unpack_from("<I", d, 176 + 4 * k)[0] for k in range(12)]
    rel = [
        ("208 == 196 + 200", tail[8] == tail[5] + tail[6]),
        ("176 + 180 == 188", tail[0] + tail[1] == tail[3]),
    ]
    out["tail_field_relations"] = (
        all(ok for _, ok in rel),
        ", ".join("%s=%s" % (n, ok) for n, ok in rel) + "  tail=%s" % tail)
    out["_tail"] = (True, tuple(tail))

    # ---- multi-material table ---------------------------------------------
    mm = p.mm
    out["mm_record_count_eq_meshes"] = (
        len(mm) == meshes, "%d vs %d" % (len(mm), meshes))
    contig = sum(1 for i in range(1, len(mm)) if mm[i][0] != mm[i - 1][0] + mm[i - 1][1])
    out["mm_starts_contiguous"] = (contig == 0, "%d breaks" % contig)
    total = sum(c for _, c in mm)
    out["mm_counts_sum_eq_singles"] = (
        total == len(p.single), "%d vs %d" % (total, len(p.single)))

    # ---- single-material table -------------------------------------------
    own_bad = []
    for i, (st, cn) in enumerate(mm):
        for k in range(cn):
            j = st + k
            if j >= len(p.single):
                own_bad.append((i, j, "past end"))
            elif p.single[j][0] != i:
                own_bad.append((i, j, p.single[j][0]))
    out["single_owner_matches_index"] = (
        not own_bad, "%d bad, first %s" % (len(own_bad), own_bad[:4]) if own_bad else "ok")

    nv, ni = len(s.vbufs), len(s.ibufs)
    vb_bad = [j for j, r in enumerate(p.single) if r[3] >= nv]
    ib_bad = [j for j, r in enumerate(p.single) if r[2] >= ni]
    out["single_vbuf_in_range"] = (not vb_bad, "%d bad" % len(vb_bad))
    out["single_ibuf_in_range"] = (not ib_bad, "%d bad" % len(ib_bad))

    # ---- dictionary mesh fields ------------------------------------------
    dmm = [i for i, m in enumerate(s.meshes) if m.multi_material_index != i]
    out["dict_mm_index_eq_own"] = (not dmm, "%d bad, first %s" % (len(dmm), dmm[:4]))

    paths = [m.path.lower() for m in s.meshes]
    out["paths_unique"] = (len(set(paths)) == len(paths),
                           "%d dupes" % (len(paths) - len(set(paths))))

    # ---- buffers referenced by the shipped meshes are inside their stream --
    vstream_len = len(s.vstream)
    istream_len = len(s.istream)
    vover = sum(1 for o, sz, c, t in s.vbufs if o + sz > vstream_len)
    iover = sum(1 for o, sz, c, t in s.ibufs if o + sz > istream_len)
    out["vbuf_offsets_inside_stream"] = (vover == 0, "%d over" % vover)
    out["ibuf_offsets_inside_stream"] = (iover == 0, "%d over" % iover)
    return out


def cross_checks(ref, cand):
    """Invariants that relate the candidate to the reference (nothing got clobbered)."""
    out = {}

    # every section keeps the 4-byte residue it has in the reference
    ra = checks(ref)["_section_residues"][1]
    cb = checks(cand)["_section_residues"][1]
    out["section_4byte_residues_preserved"] = (ra == cb, "ref %s vs cand %s" % (ra, cb))

    # the tail fields that are sizes / counts / version (everything except the four
    # absolute offsets 176, 188, 196, 208) must not move at all
    rt = checks(ref)["_tail"][1]
    ct = checks(cand)["_tail"][1]
    moved = [(176 + 4 * k, rt[k], ct[k]) for k in (1, 2, 4, 6, 7, 9, 10, 11) if rt[k] != ct[k]]
    out["tail_size_count_fields_unchanged"] = (
        not moved, "moved: %s" % moved if moved else "ok")

    # the reference's meshes must still be there, in the same relative order, with the
    # same dictionary payload
    rm, cm = ref.spk.meshes, cand.spk.meshes
    same = lambda a, b: (a.path.lower() == b.path.lower() and
                         a.bbox_min == b.bbox_min and a.bbox_max == b.bbox_max and
                         a.flags == b.flags and a.skeleton_index == b.skeleton_index)
    lost, mapping, j = [], {}, 0
    for m in rm:
        k = j
        while k < len(cm) and not same(m, cm[k]):
            k += 1
        if k == len(cm):
            lost.append(m.path)
        else:
            mapping[id(m)] = cm[k]
            j = k + 1
    out["reference_meshes_preserved_in_order"] = (
        not lost, "%d lost, first %s" % (len(lost), lost[:3]) if lost else "ok")

    # the subpart records of every preserved mesh must be byte identical
    def subs(p, mesh):
        if not p.mm:
            return None                     # packs without a material table (skeletons)
        st, cn = p.mm[mesh.multi_material_index]
        return tuple(p.single[st:st + cn])

    mism = [m.path for m in rm if id(m) in mapping and subs(ref, m) != subs(cand, mapping[id(m)])]
    out["reference_subparts_unchanged"] = (
        not mism, "%d changed, first %s" % (len(mism), mism[:3]) if mism else "ok")

    # indices must be stable: the reference's (start, count) pairs and the records they
    # cover must still sit at the same slots
    bad = []
    for i, rec in enumerate(ref.mm):
        if i >= len(cand.mm) or cand.mm[i] != rec:
            bad.append(i)
            continue
        st, cn = rec
        if st + cn <= len(cand.single) and \
                tuple(cand.single[st:st + cn]) != tuple(ref.single[st:st + cn]):
            bad.append(i)
    out["reference_mm_slots_unchanged"] = (
        not bad, "%d changed, first %s" % (len(bad), bad[:4]) if bad else "ok")

    # A mesh added by a build must be part of a dictionary chain: the entry_size at +4 is
    # the stride to the next sibling and 0 ends the chain.  So the node that sits right
    # before the new one must point at it, and the new node itself must end its chain.
    ref_paths = set(m.path.lower() for m in ref.spk.meshes)
    index_of_start = {n.start: i for i, n in enumerate(cand.nodes)}
    unchained = []
    for m in cand.spk.meshes:
        if m.path.lower() in ref_paths:
            continue
        i = index_of_start.get(m.offset)
        if i is None or i == 0:
            unchained.append((m.path, "node not found or first"))
            continue
        prev, node = cand.nodes[i - 1], cand.nodes[i]
        if prev.entry_size != node.start - prev.start:
            unchained.append((m.path, "predecessor %r strides to %d, node is at %d"
                              % (prev.name, prev.start + prev.entry_size, node.start)))
        if node.entry_size != 0:
            unchained.append((m.path, "new node ends the chain but stride is %d"
                              % node.entry_size))
    out["added_meshes_chained"] = (
        not unchained,
        "%d problem(s): %s" % (len(unchained), unchained[:3]) if unchained else "ok")
    return out


def compare(ref, cand):
    a = checks(ref)
    b = checks(cand)
    a.pop("_section_residues", None)
    b.pop("_section_residues", None)
    a.pop("_tail", None)
    b.pop("_tail", None)
    print("%-36s %-20s %s" % ("CHECK", "REFERENCE", "CANDIDATE"))
    print("-" * 100)
    problems = []
    for k in a:
        oka, deta = a[k]
        okb, detb = b[k]
        tag = "ok" if okb else ("FAIL" if oka else "n/a (ref fails)")
        print("%-36s %-20s %-6s %s" % (k, "ok" if oka else "fails", tag,
                                       detb if not okb else ""))
    cx = cross_checks(ref, cand)
    for k, (okb, detb) in cx.items():
        print("%-36s %-20s %-6s %s" % (k, "-", "ok" if okb else "FAIL",
                                       detb if not okb else ""))
        if not okb:
            problems.append((k, detb))
    for k in a:
        oka, deta = a[k]
        okb, detb = b[k]
        if oka and not okb:
            problems.append((k, detb))
    print()
    if problems:
        print("CANDIDATE FAILS %d invariant(s):" % len(problems))
        for k, det in problems:
            print("  - %-36s %s" % (k, det))
    else:
        print("ALL CHECKS THAT HOLD FOR THE REFERENCE ALSO HOLD FOR THE CANDIDATE  (all zeros)")
    return problems


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        return 1
    member = sys.argv[3] if len(sys.argv) > 3 else None
    ref = Pack(load(sys.argv[1], member))
    cand = Pack(load(sys.argv[2], member))
    print("reference: %s  (%d meshes)" % (os.path.basename(sys.argv[1]), len(ref.spk.meshes)))
    print("candidate: %s  (%d meshes)" % (os.path.basename(sys.argv[2]), len(cand.spk.meshes)))
    print()
    return 0 if not compare(ref, cand) else 2


if __name__ == "__main__":
    sys.exit(main())
