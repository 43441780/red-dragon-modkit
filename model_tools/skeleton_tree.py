"""Read a skeleton block's real hierarchy, names and bone remap.

Block layout (verified on sk_idx 2783, 49 bones, 8112 bytes):

    +0    u32 a = 1, u32 b = bone count
    +8    u32 matrix_offset      (3 x b x 48 bytes: world / local / inverse bind)
    +12   u32 parent_offset      (b x u32, -1 = root)
    +16   u32 remap_offset       (b x u32)
    +20   u32 name_offset        (concatenated names)
    +24   u32 reserved section
    +28   u32 b * 4
    +36   u16[b] name lengths
"""
import struct

import skeleton_lookup


def read_block(seg):
    a, b = struct.unpack_from("<II", seg, 0)
    if a != 1 or not (0 < b < 400):
        return None
    mat_off, par_off, remap_off, name_off = struct.unpack_from("<4I", seg, 8)
    names, _ = skeleton_lookup.pivot_names(seg)
    parents = list(struct.unpack_from("<%dI" % b, seg, par_off))
    parents = [-1 if p == 0xFFFFFFFF else p for p in parents]
    remap = list(struct.unpack_from("<%dI" % b, seg, remap_off))
    return dict(bones=b, names=names, parents=parents, remap=remap,
                matrix_offset=mat_off, parent_offset=par_off,
                remap_offset=remap_off, name_offset=name_off)


def tree(info):
    """Children lists and roots for the parent table."""
    children = {}
    roots = []
    for i, p in enumerate(info["parents"]):
        if p < 0:
            roots.append(i)
        else:
            children.setdefault(p, []).append(i)
    return roots, children


def print_tree(info):
    roots, children = tree(info)
    names = info["names"]

    def name(i):
        return names[i] if i < len(names) else ("bone_%d" % i)

    def walk(i, depth):
        print("  " * depth + name(i))
        for c in children.get(i, []):
            walk(c, depth + 1)

    for r in roots:
        walk(r, 0)


def main():
    import sys
    data = skeleton_lookup.load_skeleton_pack()
    idx = int(sys.argv[1]) if len(sys.argv) > 1 else 2783
    seg, off, size = skeleton_lookup.block_for_skidx(data, idx)
    info = read_block(seg)
    print("sk_idx %d  block @%d  %d bytes  %d bones" % (idx, off, size, info["bones"]))
    print("  matrix @%d  parents @%d  remap @%d  names @%d"
          % (info["matrix_offset"], info["parent_offset"],
             info["remap_offset"], info["name_offset"]))
    roots, _ = tree(info)
    print("  roots: %s" % [info["names"][r] if r < len(info["names"]) else r for r in roots])
    print()
    print_tree(info)


if __name__ == "__main__":
    main()
