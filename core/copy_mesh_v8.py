"""Insert a copy of a mesh at the very end of the mesh pack (v8).

The dictionary is a tree.  A directory's `entry_size` is the distance to the end of its
subtree and 0 means "up to the parent's end", so a node appended at the end of the
section needs no ancestor to grow: the trailing branch of the tree is a chain of
`entry_size == 0` directories that already reach the new section end.  Every directory
whose extent is explicit is verified afterwards by the calibrated validator.

The new mesh gets
  * one dictionary node (appended, so no existing mesh index changes),
  * one MultiMaterialMeshes record at index `new_idx` (appended),
  * its own copy of the template's SingleMaterialMeshes records (APPENDED at the end
    of that table, owner = new_idx).
Appending the single-material records is what keeps every existing (start, count) pair
and every existing owner field valid; inserting them after the template's records
instead shifts the whole tail of the table and invalidates ~1235 owner slots.
"""
import os
import struct
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import edat
import spk_dict
import spkmesh

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "archive", "builds", "out")
BASE = os.path.join(ROOT, "data", "orig", "ZZ_1_131544.orig")
TEMPLATE = "\\t-80.ase2ndfbin"
NEW = "\\t80protov2.ase2ndfbin"

# False keeps the shipped directory extents (variant "keep"/"anc"), True recomputes them.
REBUILD_EXTENTS = True
# Only meaningful when REBUILD_EXTENTS is False: make just the ancestor chain explicit.
FIX_ANCESTORS = False
ZERO_STRIDE = True
LINK_CHAIN = False
# Reuse the template's single-material range instead of adding copies (bisect switch).
SHARE_RECORDS = False
SUFFIX = ""


def sec(out, name):
    pos = 52
    for nm in spkmesh.NAMES:
        o, sz = struct.unpack_from("<II", out, pos)
        pos += 8
        cnt = None
        if nm not in ("Index1DBufferStreams", "Vertex1DBufferStreams"):
            cnt = struct.unpack_from("<I", out, pos)[0]
            pos += 4
        if nm == name:
            return o, sz, cnt
    raise KeyError(name)


def grow_section(out, name, size_delta, count_delta=1):
    pos = 52
    for nm in spkmesh.NAMES:
        if nm == name:
            struct.pack_into("<I", out, pos + 4, struct.unpack_from("<I", out, pos + 4)[0] + size_delta)
            if count_delta:
                struct.pack_into("<I", out, pos + 8,
                                 struct.unpack_from("<I", out, pos + 8)[0] + count_delta)
            return
        pos += 8
        if nm not in ("Index1DBufferStreams", "Vertex1DBufferStreams"):
            pos += 4


# The twelve u32 at +176..+220 after the section table.  Only four of them are absolute
# offsets into the pack; the rest are sizes, counts and a format version.  +200 in
# particular is a SIZE: it is 3,054,772 in both the 149,974,220-byte mesh pack and the
# 21,096,944-byte skeleton pack of the same level, and +208 == +196 + +200 holds in all
# eight shipped packs.  Shifting +200 breaks that identity.
TAIL_OFFSET_FIELDS = (176, 188, 196, 208)
TAIL_OTHER_FIELDS = (180, 184, 192, 200, 204, 212, 216, 220)


def tail(out):
    return [struct.unpack_from("<I", out, 176 + 4 * k)[0] for k in range(12)]


def shift_header(out, insert_at, delta):
    """Move the absolute offsets that point past `insert_at`; leave sizes/counts alone."""
    before = {f: struct.unpack_from("<I", out, f)[0] for f in TAIL_OTHER_FIELDS}
    for foff in TAIL_OFFSET_FIELDS:
        v = struct.unpack_from("<I", out, foff)[0]
        if v and insert_at <= v < len(out):
            struct.pack_into("<I", out, foff, v + delta)
    t = tail(out)
    for f, old in before.items():
        if t[(f - 176) // 4] != old:
            raise SystemExit("tail size/count field +%d moved (%d -> %d)"
                             % (f, old, t[(f - 176) // 4]))
    if t[8] != t[5] + t[6]:
        raise SystemExit("tail identity 208 == 196 + 200 broken: %s" % t)


def insert_into(pack_bytes, template, new_name, mm_value):
    d = bytearray(pack_bytes)
    s = spkmesh.Spk(data=bytes(d))
    off, size, count = s.sections["Dictionary"]
    nodes = spk_dict.parse(bytes(d), off, size)
    ti = [i for i, n in enumerate(nodes) if n.name.lower() == template.lower()][0]
    tpl = nodes[ti]
    mesh_idx = sum(1 for n in nodes[:ti] if n.group == 0)

    name = new_name.encode("latin-1")
    body = struct.pack("<6f", *tpl.bbox) + struct.pack("<I", tpl.flags)
    body += struct.pack("<HH", mm_value, tpl.sk_idx) + name + b"\0"
    if len(name) % 2 == 0:
        body += b"\0"
    raw = bytearray(struct.pack("<iI", 0, 8 + len(body)) + body)
    while len(raw) % 4:                 # keep every later section 4-byte aligned
        raw.append(0)
    # entry_size at +4 is the stride to the NEXT SIBLING in the dictionary chain, and 0
    # means "last in this chain".  This node is appended after everything, so it is the
    # last sibling and the stride must be 0; writing its own length made the engine's
    # walk (`edi += [edi+4]` at 0x57AA6E) run past the section and crash at 0x57AB7A.
    struct.pack_into("<I", raw, 4, 0 if ZERO_STRIDE else len(raw))
    raw = bytes(raw)

    node = spk_dict.Node()
    node.group = 0
    node.entry_size = len(raw)
    node.name = new_name.lstrip("\\")
    node.raw = raw
    node.depth = nodes[-1].depth        # unused for leaves, kept consistent
    node.start = off + size             # appended at the very end of the section

    # Three variants of the same appended node, differing only in how the directory
    # extents are dealt with.  All three were run in-game; see docs/HANDOVER.md section 8.
    #   build : recompute every directory extent (spk_dict.rebuild)   -> stuck at loading
    #   keep  : leave the shipped extents untouched                   -> "il manque des meshs"
    #   anc   : make only the new node's ancestor chain explicit      -> untested yet
    before_zeros = sum(1 for n in nodes if n.group != 0 and not n.entry_size)
    insert_at = off + size
    after_zeros = before_zeros
    touched = []
    if REBUILD_EXTENTS:
        allnodes = nodes + [node]
        new_dict = spk_dict.rebuild(allnodes)
        delta = len(new_dict) - size
        after_zeros = sum(1 for n in spk_dict.parse(new_dict, 0, len(new_dict))
                          if n.group != 0 and not n.entry_size)
        d = d[:off] + new_dict + d[off + size:]
    else:
        d = d[:insert_at] + raw + d[insert_at:]
        delta = len(raw)
        if LINK_CHAIN:
            # The last shipped node terminates its chain with a stride of 0.  Appending
            # after it leaves that terminator in place, so the engine's walk
            # (`edi += [edi+4]`, 0x57AA6E) never reaches the new node and counts one mesh
            # less than the header claims -> 0x29A "il manque des meshs".
            # Retargeting the old terminator at the new node is the whole fix: 4 bytes
            # change, no directory extent is touched.
            prev = nodes[-1]
            if prev.group != 0:
                raise SystemExit("last dictionary node is a directory (%r); "
                                 "appending a sibling is not valid here" % prev.name)
            if prev.entry_size != 0:
                raise SystemExit("last dictionary node has a non-zero stride (%d)"
                                 % prev.entry_size)
            link = insert_at - prev.start
            struct.pack_into("<I", d, prev.start + 4, link)
            touched.append((prev.name, 0, link))
            print("relinked the old chain terminator %r: stride 0 -> %d"
                  % (prev.name, link))
        if FIX_ANCESTORS:
            # Only the directories that actually have to swallow the new node: walk the
            # rightmost path (the chain of enclosing directories of the appended node).
            # A zero extent means "this branch runs to here", which for the rightmost
            # branch is the end of the section - exactly where the node went.  Turn just
            # those into explicit extents; leave the other ~1500 zeros alone.
            new_end = insert_at + delta
            depth = nodes[-1].depth
            for i in range(len(nodes) - 1, -1, -1):
                n = nodes[i]
                if n.group == 0 or n.depth >= depth:
                    continue
                depth = n.depth
                if n.depth == 0:
                    continue                    # the root's 0 already means "to the end"
                if not n.entry_size:
                    struct.pack_into("<I", d, n.start + 4, new_end - n.start)
                    touched.append((n.name, 0, new_end - n.start))
                elif n.start + n.entry_size == insert_at:
                    struct.pack_into("<I", d, n.start + 4, n.entry_size + delta)
                    touched.append((n.name, n.entry_size, n.entry_size + delta))
            after_zeros = before_zeros - len([t for t in touched if t[1] == 0])
            print("ancestor chain made explicit (%d dirs):" % len(touched))
            for nm, old, new in touched:
                print("   %-14r %d -> %d" % (nm, old, new))

    # section table + counts
    pos = 52
    for nm in spkmesh.NAMES:
        o, sz = struct.unpack_from("<II", d, pos)
        if nm == "Dictionary":
            struct.pack_into("<II", d, pos, off, size + delta)
        elif o >= insert_at:
            struct.pack_into("<I", d, pos, o + delta)
        pos += 8
        if nm not in ("Index1DBufferStreams", "Vertex1DBufferStreams"):
            if nm == "Dictionary":
                struct.pack_into("<I", d, pos, count + 1)
            pos += 4
    shift_header(d, insert_at, delta)
    co = struct.unpack_from("<I", d, 40)[0]
    if co >= insert_at:
        struct.pack_into("<I", d, 40, co + delta)
        struct.pack_into("<I", d, 36, co + delta)
    struct.pack_into("<I", d, 12, len(d))
    struct.pack_into("<I", d, 48, count + 1)
    return bytes(d), mesh_idx, (delta, before_zeros, after_zeros)


def main():
    global REBUILD_EXTENTS, FIX_ANCESTORS, ZERO_STRIDE, LINK_CHAIN, SHARE_RECORDS, SUFFIX
    if "--share-records" in sys.argv:
        # chain-link node, but the subpart records are the template's own range
        REBUILD_EXTENTS = False
        LINK_CHAIN = True
        SHARE_RECORDS = True
        SUFFIX = "_sr"
    if "--chain-link" in sys.argv:
        # retarget the old chain terminator at the new node; touch nothing else
        REBUILD_EXTENTS = False
        LINK_CHAIN = True
        SUFFIX = "_cl"
    if "--keep-extents" in sys.argv:
        REBUILD_EXTENTS = False
        SUFFIX = "_noext"
    if "--zero-stride" in sys.argv:
        # leave every extent as shipped, just terminate the new chain with 0
        REBUILD_EXTENTS = False
        ZERO_STRIDE = True
        SUFFIX = "_zs"
    if "--ancestors-only" in sys.argv:
        REBUILD_EXTENTS = False
        FIX_ANCESTORS = True
        ZERO_STRIDE = False
        SUFFIX = "_anc"
    if "--anc-zero" in sys.argv:
        REBUILD_EXTENTS = False
        FIX_ANCESTORS = True
        ZERO_STRIDE = True
        SUFFIX = "_anczs"
    c = edat.EdatContainer(BASE)
    mesh_e = [x for x in c.files if x.path.lower().endswith("mesh_all.spk")][0]
    skel_e = [x for x in c.files if x.path.lower().endswith("skeleton_all.spk")][0]

    # mesh pack: the new entry needs its own multi-material record
    d = bytearray(c.read(mesh_e))
    s = spkmesh.Spk(data=bytes(d))
    s2 = s
    nodes = spk_dict.parse(bytes(d), *s.sections["Dictionary"][:2])
    ti = [i for i, n in enumerate(nodes) if n.name.lower() == TEMPLATE.lower()][0]
    mesh_idx = sum(1 for n in nodes[:ti] if n.group == 0)
    new_idx = len(s2.meshes)            # appended after every existing mesh
    out, _, info = insert_into(bytes(d), TEMPLATE, NEW, new_idx)
    print("mesh dictionary %+d bytes, zero-extent dirs %d -> %d"
          % (info[0], info[1], info[2]))

    # multi-material: append a record at new_idx (copy of the template's)
    d = bytearray(out)
    mo, msz, mcnt = sec(d, "MultiMaterialMeshes")
    s2 = spkmesh.Spk(data=bytes(d))
    tpl_rec = s2.multi[mesh_idx]
    old_scnt = sec(d, "SingleMaterialMeshes")[2]
    if new_idx != mcnt:
        raise SystemExit("new mesh index %d is not the end of the mm table (%d)"
                         % (new_idx, mcnt))
    if old_scnt != sum(c for _, c in s2.multi):
        raise SystemExit("single count %d != sum of mm counts" % old_scnt)
    at = mo + new_idx * 4                       # == end of the mm table
    # SHARE_RECORDS: point the new mesh at the template's own single-material range
    # instead of adding copies.  That isolates "new dictionary node" from "new subpart
    # records" - the owner field then deliberately does not match the new index.
    mm_start = tpl_rec[0] if SHARE_RECORDS else old_scnt
    d = d[:at] + struct.pack("<HH", mm_start, tpl_rec[1]) + d[at:]
    grow_section(d, "MultiMaterialMeshes", 4)
    pos = 52
    for nm in spkmesh.NAMES:
        o, sz = struct.unpack_from("<II", d, pos)
        if nm != "MultiMaterialMeshes" and o >= at:
            struct.pack_into("<I", d, pos, o + 4)
        pos += 8
        if nm not in ("Index1DBufferStreams", "Vertex1DBufferStreams"):
            pos += 4
    shift_header(d, at, 4)
    co = struct.unpack_from("<I", d, 40)[0]
    if co > at:
        struct.pack_into("<I", d, 40, co + 4)
        struct.pack_into("<I", d, 36, co + 4)
    struct.pack_into("<I", d, 12, len(d))
    print("multi-material record (%d,%d) at index %d" % (old_scnt, tpl_rec[1], new_idx))

    # ---- single-material: give the new mesh its OWN records (owner = new_idx) ----
    so, ssz, scnt = sec(d, "SingleMaterialMeshes")
    tpl_start, tpl_count = tpl_rec
    blob = b""
    for k in range(0 if SHARE_RECORDS else tpl_count):
        r = list(struct.unpack_from("<6H", d, so + (tpl_start + k) * 12))
        r[0] = new_idx
        blob += struct.pack("<6H", *r)
    at2 = so + scnt * 12                        # end of the single table
    if at2 != so + ssz:
        raise SystemExit("single table size %d != %d records * 12" % (ssz, scnt))
    d = d[:at2] + blob + d[at2:]
    grow_section(d, "SingleMaterialMeshes", len(blob), 0 if SHARE_RECORDS else tpl_count)
    pos = 52
    for nm in spkmesh.NAMES:
        o, sz = struct.unpack_from("<II", d, pos)
        if nm != "SingleMaterialMeshes" and o >= at2:
            struct.pack_into("<I", d, pos, o + len(blob))
        pos += 8
        if nm not in ("Index1DBufferStreams", "Vertex1DBufferStreams"):
            pos += 4
    shift_header(d, at2, len(blob))
    co = struct.unpack_from("<I", d, 40)[0]
    if co > at2:
        struct.pack_into("<I", d, 40, co + len(blob))
        struct.pack_into("<I", d, 36, co + len(blob))
    struct.pack_into("<I", d, 12, len(d))
    print("single-material records %d..%d (owner %d), table %d -> %d"
          % (scnt, scnt + tpl_count - 1, new_idx, scnt, scnt + tpl_count))
    open(os.path.join(OUT, "_v8%s_mesh.spk" % SUFFIX), "wb").write(bytes(d))

    # skeleton pack: same node, no mm record needed
    kd, _, kgrown = insert_into(c.read(skel_e), TEMPLATE, NEW, 0xCDCD)
    open(os.path.join(OUT, "_v8%s_skel.spk" % SUFFIX), "wb").write(kd)
    print("skeleton ancestors grown:", kgrown)

    # ---- verify: calibrated against the untouched original ----
    import validate_mesh_pack
    rc = 0
    for label, member, out_name in (
            ("mesh pack", "mesh_all.spk", "_v8%s_mesh.spk" % SUFFIX),
            ("skeleton pack", "skeleton_all.spk", "_v8%s_skel.spk" % SUFFIX)):
        ref = validate_mesh_pack.Pack(validate_mesh_pack.load(BASE, member))
        cand = validate_mesh_pack.Pack(
            open(os.path.join(OUT, out_name), "rb").read())
        print()
        print("### %s: %s vs %s" % (label, member, out_name))
        problems = validate_mesh_pack.compare(ref, cand)
        rc |= 1 if problems else 0
    cand = validate_mesh_pack.Pack(open(os.path.join(OUT, "_v8%s_mesh.spk" % SUFFIX), "rb").read())
    cp = [m for m in cand.spk.meshes if "protov2" in m.path.lower()]
    print()
    if not cp:
        print("new entry: MISSING")
        return rc | 1
    new = cp[0]
    tpl = [m for m in cand.spk.meshes if m.name.lower() == TEMPLATE.lower()][0]
    print("new entry: %s  idx %d  mm %d  sk %d  subparts %s  bbox %s" % (
        new.path, cand.spk.meshes.index(new), new.multi_material_index,
        new.skeleton_index, cand.mm[new.multi_material_index],
        "= template" if (new.bbox_min, new.bbox_max) == (tpl.bbox_min, tpl.bbox_max)
        else "DIFFERENT"))
    print("template : %s  idx %d  mm %d  subparts %s" % (
        tpl.path, cand.spk.meshes.index(tpl), tpl.multi_material_index,
        cand.mm[tpl.multi_material_index]))
    print("the new mesh reuses the template's vertex/index buffers, so the only new")
    print("bytes are one dictionary node, one mm record and one copy of the subparts.")
    return rc



if __name__ == "__main__":
    sys.exit(main())
