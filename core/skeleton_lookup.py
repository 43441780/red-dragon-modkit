"""Skeleton lookups: sk_idx -> block -> pivot names and bone hierarchy.

The skeleton pack stores a flat (offset, size) table right after the dictionary:

    header +176:  u32 table_offset, u32 table_size, u32 skeleton_count
    table entry i: u32 offset, u32 size           (i == sk_idx)

That table is what ties a mesh (via its dictionary `skeleton_index`) to its block.
"""
import os
import struct
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import game_data

TABLE_OFF_FIELD = 176


def load_skeleton_pack():
    g = game_data.GameData()
    for k, e in g.packs:
        if "skeleton_all" in e.path:
            return g.read(k, e)
    raise SystemExit("skeleton pack not found")


BLOCK_BASE = 3289092      # start of the skeleton block stream (see header +184)


def table(data):
    """(offset, size) per sk_idx.  The offsets are RELATIVE to BLOCK_BASE.

    Getting this wrong is a trap: entry 2783's raw value (13,444,032) happens to
    equal the absolute position of a *different* skeleton's block, so reading it
    as absolute yields a perfectly valid block with the wrong unit's pivots.
    Every correctly based block starts with `01 00 00 00 <bone_count>`.
    """
    off, size, count = struct.unpack_from("<III", data, TABLE_OFF_FIELD)
    return [struct.unpack_from("<II", data, off + i * 8) for i in range(count)]


def block_offset(data, sk_idx):
    off, size = table(data)[sk_idx]
    return BLOCK_BASE + off, size


def block_for_skidx(data, sk_idx):
    off, size = block_offset(data, sk_idx)
    return data[off:off + size], off, size


def pivot_names(seg, start=0):
    """Pivot names of a skeleton block.

    Real layout (verified on sk_idx 2783, block 16,733,124):

        +0   u32 a = 1, u32 b = bone count
        +8   u32 x6: section offsets; the 4th (+20) is the name blob
        +36  u16[b] name lengths
        ...
        +names_off   concatenated names

    If the length table does not add up, fall back to segmenting the blob with the
    known token list (older blocks store the names right after the header).
    """
    if len(seg) < 44:
        return [], ""
    a, b = struct.unpack_from("<II", seg, start)
    names_off = struct.unpack_from("<I", seg, start + 20)[0] if a == 1 else 0
    if a == 1 and 0 < b < 400 and 0 < names_off < len(seg):
        lens = list(struct.unpack_from("<%dH" % b, seg, start + 36))
        total = sum(lens)
        end = names_off + total
        if end <= len(seg) and all(2 <= L <= 60 for L in lens):
            blob = seg[names_off:end]
            out = []
            p = 0
            for L in lens:
                out.append(blob[p:p + L].decode("latin-1"))
                p += L
            return out, ""
    # fallback: names immediately after the 8-byte header
    p = start + 8
    while p < len(seg) and 32 <= seg[p] < 127:
        p += 1
    blob = seg[start + 8:p].decode("latin-1")
    tokens = ["fx_fumee_chenille_d", "fx_fumee_chenille_g", "fx_tourelle1_tir_",
              "fx_stress_", "axe_canon_", "chenille_droite_", "chenille_gauche_",
              "roue_elev_d", "roue_elev_g", "tourelle_", "roue_d", "roue_g",
              "canon_", "chassis", "radar", "fake"]
    out = []
    i = 0
    while i < len(blob):
        hit = None
        for t in tokens:
            if blob.startswith(t, i):
                hit = t
                break
        if hit is None:
            return out, blob[i:]
        j = i + len(hit)
        k = j
        while k < len(blob) and blob[k].isdigit():
            k += 1
        if k > j and (k - j) <= 2:
            j = k
        elif k > j:
            return out, blob[i:]
        out.append(blob[i:j])
        i = j
    return out, ""


def main():
    data = load_skeleton_pack()
    tab = table(data)
    print("skeleton table: %d entries" % len(tab))
    idx = int(sys.argv[1]) if len(sys.argv) > 1 else 2783
    seg, off, size = block_for_skidx(data, idx)
    print("sk_idx %d -> offset %d size %d" % (idx, off, size))
    names, rest = pivot_names(seg)
    print("names (%d):" % len(names), names)
    if rest:
        print("leftover:", rest[:40])
    seg2, _, _ = block_for_skidx(data, idx + 1)
    n2, _ = pivot_names(seg2)
    print("next block names (%d):" % len(n2), n2[:8], "...")


if __name__ == "__main__":
    main()
