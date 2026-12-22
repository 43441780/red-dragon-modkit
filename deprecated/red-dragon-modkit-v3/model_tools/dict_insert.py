"""Insert a mesh node into a MESH pack by rebuilding the dictionary links correctly.

The dictionary is a flattened DFS tree stored directly in the file (see docs/B5_WALKER_NOTES.md):

    node +0x00  i32 child_off   >0: first offset (directory); 0: leaf
    node +0x04  u32 next_off    next sibling offset (0 = last sibling)
    node +0x08  name            directories; mesh nodes put bbox/flags/mm/sk first (+0x28 name)

tools/insert_before_last.py only massaged single links, which produced a dictionary the engine
walks in circles (check_dict_tree.py reports >1500 problems).  This tool:

  1. parses the pristine node table and rebuilds the parent/child structure from the links;
  2. appends a MultiMaterialMeshes record + copies of the donor's SingleMaterialMeshes records
     (owner = the new index) at the END, so no existing index shifts;
  3. inserts the new leaf as the last child of the requested directory;
  4. lays the nodes out linearly in DFS order and recomputes every child/next link;
  5. rewrites the sections via pack_sections.rewrite and fixes the mesh count.

    python tools\\dict_insert.py <in.spk> <out.spk> <leaf-name> <sibling-substr> [donor-substr]
"""
import os
import struct
import sys

ROOT = r"D:\DeepSeek Harnees\WarGame Red Dragon"
sys.path.insert(0, ROOT + r"\tools")
import check_dict_tree
import pack_sections
import spk_dict
import spkmesh

SINGLE_REC = 12


class N(object):
    __slots__ = ("start", "group", "entry_size", "raw", "name", "is_dir",
                 "children", "parent", "new_start")


def load(path):
    data = open(path, "rb").read()
    s = spkmesh.Spk(data=data)
    doff, dsize, _dcount = s.sections["Dictionary"]
    nodes = spk_dict.parse(data, doff, dsize)
    by_start = {}
    for n in nodes:
        o = N()
        o.start, o.group, o.entry_size = n.start, n.group, n.entry_size
        o.raw = bytes(data[n.start:n.start + len(n.raw)])
        o.name = n.name
        o.is_dir = n.group != 0
        o.children = []
        o.parent = None
        by_start[n.start] = o
    root = by_start[nodes[0].start]
    order = []

    def walk(node, parent):
        node.parent = parent
        order.append(node)
        child = node.group
        if child > 0:
            walk(by_start[node.start + child], node)
        nxt = node.entry_size
        if nxt:
            walk(by_start[node.start + nxt], parent)

    walk(root, None)
    assert len(order) == len(nodes), "walk visited %d of %d" % (len(order), len(nodes))
    for n in order:
        if n.parent is not None:
            n.parent.children.append(n)
    return data, s, order, root


def make_leaf(name, mm_idx, sk_idx, bbox, flags):
    raw = bytearray(struct.pack("<iI", 0, 0))
    raw += struct.pack("<6f", *bbox)
    raw += struct.pack("<I", flags)
    raw += struct.pack("<HH", mm_idx, sk_idx)
    nb = name.encode("latin-1")
    raw += nb + b"\0"
    if (len(nb) + 1) % 2 == 1:
        raw += b"\0"
    return bytes(raw)


def layout(order):
    pos = 0
    for n in order:
        n.new_start = pos
        pos += len(n.raw)
    for n in order:
        child = n.children[0] if n.children else None
        sib = None
        if n.parent is not None:
            kids = n.parent.children
            i = kids.index(n)
            sib = kids[i + 1] if i + 1 < len(kids) else None
        child_off = (child.new_start - n.new_start) if child else 0
        next_off = (sib.new_start - n.new_start) if sib else 0
        buf = bytearray(n.raw)
        struct.pack_into("<iI", buf, 0, child_off, next_off)
        n.raw = bytes(buf)
    return pos


def main():
    src, dst, leaf_name = sys.argv[1:4]
    sibling_sub = sys.argv[4]
    donor_sub = sys.argv[5] if len(sys.argv) > 5 else sibling_sub
    data, s, order, root = load(src)
    print("parsed %d nodes, root children=%d" % (len(order), len(root.children)))

    # build full paths so a selector like "assets\\3d\\units\\us\\m35_cargo\" is unambiguous
    def fullpath(n):
        parts = []
        while n is not None:
            parts.append(n.name)
            n = n.parent
        return "".join(reversed(parts))

    # the selector may name a directory (insert into it) or a mesh leaf (insert next to it);
    # when it contains a backslash it is matched against the full dictionary path.
    anchor = None
    if "\\" in sibling_sub or "/" in sibling_sub:
        want = sibling_sub.lower().replace("/", "\\").rstrip("\\")
        for n in order:
            if n.is_dir and fullpath(n).lower().rstrip("\\").endswith(want):
                anchor = n
                break
    else:
        for n in order:
            if sibling_sub.lower() in n.name.lower():
                anchor = n if n.is_dir else n.parent
                if anchor is not None:
                    break
    donor = None
    for n in order:
        if not n.is_dir and donor_sub.lower() in n.name.lower():
            donor = n
            break
    if anchor is None or donor is None:
        raise SystemExit("sibling/donor not found (anchor=%r donor=%r)"
                         % (anchor.name if anchor else None, donor.name if donor else None))
    print("anchor dir %r (%d children), donor %r" % (anchor.name, len(anchor.children), donor.name))

    d_mm = struct.unpack_from("<H", donor.raw, 36)[0]
    d_sk = struct.unpack_from("<H", donor.raw, 38)[0]
    bbox = struct.unpack_from("<6f", donor.raw, 8)
    flags = struct.unpack_from("<I", donor.raw, 32)[0]

    # ---- append material records -------------------------------------------------
    mo, msz, mcnt = s.sections["MultiMaterialMeshes"]
    so, ssz, scnt = s.sections["SingleMaterialMeshes"]
    mm_start, mm_count = struct.unpack_from("<HH", s.data, mo + d_mm * 4)
    new_index = mcnt
    print("donor mm=%d (single start=%d count=%d) -> new mm index %d"
          % (d_mm, mm_start, mm_count, new_index))

    # the appended material record must point at the single records we append at the end,
    # otherwise it aliases the donor's records (owners would still say 6140)
    multi = bytearray(s.data[mo:mo + msz])
    multi += struct.pack("<HH", scnt, mm_count)
    single = bytearray(s.data[so:so + ssz])
    for k in range(mm_count):
        rec = bytearray(s.data[so + (mm_start + k) * SINGLE_REC:
                                so + (mm_start + k + 1) * SINGLE_REC])
        struct.pack_into("<H", rec, 0, new_index)
        single += rec

    # ---- insert the leaf ---------------------------------------------------------
    node = N()
    node.start = node.group = node.entry_size = 0
    node.raw = make_leaf(leaf_name, new_index, d_sk, bbox, flags)
    node.name, node.is_dir, node.children, node.parent = leaf_name, False, [], anchor
    anchor.children.append(node)
    # re-walk the tree so the new child is laid out inside its parent's subtree: the shipped
    # packs keep every subtree contiguous, and path reconstruction (ours and the engine's)
    # assumes that.  Appending to the end of the file only works when the parent is the very
    # last subtree.
    order = []

    def dfs(n):
        order.append(n)
        for c in n.children:
            dfs(c)

    dfs(root)
    size = layout(order)
    blob = b"".join(n.raw for n in order)
    assert len(blob) == size
    print("dictionary: %d bytes, %d nodes" % (size, len(order)))

    n_mesh = len([n for n in order if not n.is_dir])
    out = pack_sections.rewrite(
        data,
        {"Dictionary": blob, "MultiMaterialMeshes": bytes(multi),
         "SingleMaterialMeshes": bytes(single)},
        counts={"Dictionary": n_mesh,
                "MultiMaterialMeshes": mcnt + 1,
                "SingleMaterialMeshes": scnt + mm_count})
    out = bytearray(out)
    struct.pack_into("<I", out, 48, n_mesh)      # header mesh count
    open(dst, "wb").write(bytes(out))
    print("wrote", dst, len(out), "bytes; mesh count %d, mm %d, single %d"
          % (n_mesh, mcnt + 1, scnt + mm_count))

    print("\n-- check_dict_tree --")
    bad = check_dict_tree.check(dst)
    s2 = spkmesh.Spk(data=bytes(out))
    hits = [m for m in s2.meshes if leaf_name.lower().strip("\\") in m.path.lower()]
    print("\nmeshes=%d  new node: %s (mm=%s)"
          % (len(s2.meshes), hits[0].path if hits else "NOT FOUND",
             hits[0].multi_material_index if hits else "-"))
    if hits:
        sub = s2.subparts(hits[0])
        print("new node subparts:", sub)
        raw, cnt, _ti, _c = s2.vertices(sub[0][3])
        print("new node vbuf decodes to %d vertices" % cnt)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
