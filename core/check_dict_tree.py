"""Validate the mesh-pack dictionary against the "flattened tree" model.

Model derived from the engine walker at 0x57AB50 (see docs/B5_WALKER_NOTES.md):

    node +0x00  i32 child_off   > 0: offset to the first child (directory)
                                 == 0: leaf (mesh), name at +0x28
                                 < 0: leaf, name at node + child_off
    node +0x04  u32 next_off    offset to the next sibling (0 = last sibling)
    node +0x08  name            directories; mesh nodes have bbox/flags/mm/sk first

So every "depth"/"subtree size" reading of those fields is wrong; they are relative links in a
flattened DFS tree.  This script checks the links are consistent, so a pack can be validated
before shipping it to the game.

    python core\\check_dict_tree.py <pack.spk>
"""
import os
import struct
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import spk_dict
import spkmesh


def check(path):
    data = open(path, "rb").read()
    s = spkmesh.Spk(data=data)
    doff, dsize, dcount = s.sections["Dictionary"]
    nodes = spk_dict.parse(data, doff, dsize)
    by_start = {n.start: n for n in nodes}
    dict_end = doff + dsize
    print("== %s ==" % path)
    print("dictionary: off=%d size=%d nodes=%d (header count=%d)"
          % (doff, dsize, len(nodes), dcount))
    errors = []

    # 1) every node must be reachable from the root through child/next links
    seen = set()
    stack = [nodes[0].start]
    while stack:
        st = stack.pop()
        if st in seen:
            errors.append("cycle/revisit at node offset %d ('%s')"
                          % (st, by_start.get(st).name if st in by_start else "?"))
            continue
        seen.add(st)
        n = by_start.get(st)
        if n is None:
            errors.append("link points outside the node table: %d" % st)
            continue
        child = n.group
        if child > 0:
            if child < 8:
                errors.append("node %d ('%s') child_off=%d too small" % (st, n.name, child))
            else:
                stack.append(st + child)
        nxt = n.entry_size
        if nxt:
            stack.append(st + nxt)
    missing = [n for n in nodes if n.start not in seen]
    if missing:
        errors.append("%d node(s) unreachable, first: %d '%s'"
                      % (len(missing), missing[0].start, missing[0].name))

    # 2) every directory's first child must be the node that immediately follows it
    name_end = {}
    for n in nodes:
        if n.group != 0:
            name_end[n.start] = n.start + 8 + len(n.name.encode("latin-1")) + 1
    for n in nodes:
        if n.group > 0:
            want = name_end[n.start]
            got = n.start + n.group
            if (want + 7) // 8 * 8 != (got + 7) // 8 * 8 and want != got:
                errors.append("dir %d ('%s') child at %d, first node after name at %d"
                              % (n.start, n.name, got, want))

    # 3) sibling links must land on a node start
    for n in nodes:
        if n.entry_size:
            tgt = n.start + n.entry_size
            if tgt not in by_start:
                errors.append("node %d ('%s') next_off=%d -> %d is not a node start"
                              % (n.start, n.name, n.entry_size, tgt))
            elif tgt == n.start:
                errors.append("node %d ('%s') next_off points at itself" % (n.start, n.name))

    # 4) leaves must use child_off == 0 (mesh nodes) and keep their name at +0x28
    for n in nodes:
        if n.group < 0:
            errors.append("leaf %d ('%s') uses the negative-name encoding" % (n.start, n.name))

    if errors:
        print("%d problem(s):" % len(errors))
        for e in errors[:40]:
            print("  -", e)
    else:
        print("all links consistent")
    return len(errors)


if __name__ == "__main__":
    rc = 0
    for p in sys.argv[1:]:
        rc |= 1 if check(p) else 0
    sys.exit(rc)
