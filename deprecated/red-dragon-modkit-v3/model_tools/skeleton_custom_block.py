"""Add one custom bone to an existing skeleton block, then repoint its table entry.

Input is a skeleton pack where the target table entry already exists (we use the
cloned T-80U block from skeleton_add_block.py). The rebuilt block is larger, so it
is appended at EOF and the table entry is repointed.
"""
import struct
import sys

ROOT = r"D:\DeepSeek Harnees\WarGame Red Dragon"
sys.path.insert(0, ROOT + r"\tools")
import skeleton_lookup
import skeleton_tree
import spkmesh


def parse_block(block):
    a, b = struct.unpack_from("<II", block, 0)
    assert a == 1
    mat, par, remap, name = struct.unpack_from("<4I", block, 8)
    lens = list(struct.unpack_from("<%dH" % b, block, 36))
    names = []
    p = name
    for L in lens:
        names.append(block[p:p + L].decode("latin-1"))
        p += L
    parents = list(struct.unpack_from("<%dI" % b, block, par))
    remap_values = list(struct.unpack_from("<%dI" % b, block, remap))
    matrices = bytes(block[mat:mat + b * 144])
    return b, names, parents, remap_values, matrices


def build_block(b, names, parents, remaps, matrices):
    b2 = b + 1
    new_name = "custom_gun"
    names2 = names + [new_name]
    parents2 = parents + [0]
    remaps2 = remaps + [b]
    mat2 = matrices + matrices[:144]
    lens = b"".join(struct.pack("<H", len(n)) for n in names2)
    matrix_off = 36 + len(lens)
    if matrix_off % 2:
        matrix_off += 1
    parent_off = matrix_off + b2 * 144
    remap_off = parent_off + b2 * 4
    name_off = remap_off + b2 * 4
    out = bytearray(struct.pack("<II", 1, b2))
    out += struct.pack("<4I", matrix_off, parent_off, remap_off, name_off)
    out += struct.pack("<3I", b2 * 144, b2 * 4, b2 * 4)
    out += lens
    while len(out) < matrix_off:
        out.append(0)
    out += mat2
    out += struct.pack("<%dI" % b2, *parents2)
    out += struct.pack("<%dI" % b2, *remaps2)
    out += "".join(names2).encode("latin-1") + b"\0"
    while len(out) % 4:
        out.append(0)
    return bytes(out)


def main(src, dst, sk_idx, out_sk_idx):
    sk_idx, out_sk_idx = int(sk_idx), int(out_sk_idx)
    d = bytearray(open(src, "rb").read())
    toff, tsize, cnt = struct.unpack_from("<III", d, 176)
    base = toff + tsize
    table = [struct.unpack_from("<II", d, toff + i * 8) for i in range(cnt)]
    off, size = table[sk_idx]
    block = bytes(d[base + off:base + off + size])
    b, names, parents, remaps, matrices = parse_block(block)
    nb = build_block(b, names, parents, remaps, matrices)
    # append new block at EOF
    new_off = len(d) - base
    d += nb
    # repoint table entry
    struct.pack_into("<II", d, toff + sk_idx * 8, new_off, len(nb))
    old_total = max(o + s for o, s in table)
    struct.pack_into("<I", d, 192, old_total + len(nb))
    struct.pack_into("<I", d, 12, len(d))
    struct.pack_into("<I", d, 36, len(d))
    struct.pack_into("<I", d, 40, len(d))
    open(dst, "wb").write(d)
    # validate
    info = skeleton_tree.read_block(nb)
    print("sk_idx", sk_idx, "-> block", len(nb), "bones", info["bones"],
          "names_tail", info["names"][-3:])
    s = spkmesh.Spk(dst)
    print("pack meshes", len(s.meshes), "file", len(d))
    return 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:5]))
