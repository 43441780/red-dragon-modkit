"""Rename a skeleton dictionary leaf in place (same length) and patch sk_idx.

No section/dictionary rebuild: the skeleton pack layout stays byte-identical in size,
which is required by the engine loader.
"""
import struct
import sys

ROOT = r"D:\DeepSeek Harnees\WarGame Red Dragon"
sys.path.insert(0, ROOT + r"\tools")
import spk_dict
import spkmesh


def main(src, dst, old_leaf, new_leaf, new_sk_idx=None):
    if len(old_leaf) != len(new_leaf):
        raise SystemExit("leaf rename must be same length")
    d = bytearray(open(src, "rb").read())
    s = spkmesh.Spk(src)
    off, size, count = s.sections["Dictionary"]
    nodes = spk_dict.parse(s.data, off, size)
    hits = 0
    for n in nodes:
        if n.group != 0 or old_leaf.lower() not in n.name.lower():
            continue
        name_off = n.start + 4 + 4 + 24 + 4 + 2 + 2
        if name_off + len(old_leaf) > len(d):
            continue
        d[name_off:name_off + len(new_leaf)] = new_leaf.encode("latin-1")
        if new_sk_idx is not None:
            struct.pack_into("<H", d, n.start + 38, int(new_sk_idx))
        hits += 1
    if hits != 1:
        raise SystemExit("expected 1 hit, got %d" % hits)
    open(dst, "wb").write(d)
    s2 = spkmesh.Spk(dst)
    h = [m for m in s2.meshes if new_leaf.lower() in m.path.lower()]
    print("inplace renamed", hits, "->", dst, "hit", h[0].path if h else None,
          "sk", h[0].skeleton_index if h else None)
    return 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:6]))
