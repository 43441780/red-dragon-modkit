"""Append a cloned skeleton block to a skeleton SPK and return its new sk_idx.

Round-1 tool for the skeleton project:
- skeleton table lives at header+176 (table_offset, table_size, count)
- skeleton blocks live immediately after the table (base = table_offset + table_size)
- each table entry is (block_offset, block_size), relative to the block base
"""
import json
import struct
import sys

ROOT = r"D:\DeepSeek Harnees\WarGame Red Dragon"
sys.path.insert(0, ROOT + r"\tools")
import skeleton_lookup
import spkmesh


def main(src, dst, donor_idx):
    donor_idx = int(donor_idx)
    data = bytearray(open(src, "rb").read())
    toff, tsize, cnt = struct.unpack_from("<III", data, 176)
    table_end = toff + tsize
    table = [struct.unpack_from("<II", data, toff + i * 8) for i in range(cnt)]
    base = table_end
    donor_off, donor_size = table[donor_idx]
    block = bytes(data[base + donor_off:base + donor_off + donor_size])
    old_total = max(o + s for o, s in table)
    new_idx = cnt
    # Insert one 8-byte table entry before the block stream; block data shifts +8.
    new = bytearray(data[:table_end])
    new += struct.pack("<II", old_total, len(block))
    new += data[table_end:]
    new += block
    # Header fields: table size/count, file size, header/content EOF pointers.
    struct.pack_into("<I", new, 180, tsize + 8)
    struct.pack_into("<I", new, 184, cnt + 1)
    # header+188 = absolute skeleton block base; +192 = total block bytes.
    struct.pack_into("<I", new, 188, table_end + 8)
    struct.pack_into("<I", new, 192, old_total + len(block))
    struct.pack_into("<I", new, 12, len(new))
    struct.pack_into("<I", new, 36, len(new))
    struct.pack_into("<I", new, 40, len(new))
    # Move the (empty) index/vertex stream pointers to the new EOF.
    p = 52
    for nm in spkmesh.NAMES:
        o, sz = struct.unpack_from("<II", new, p)
        if nm in ("Index1DBufferStreams", "Vertex1DBufferStreams"):
            struct.pack_into("<I", new, p, len(new))
        p += 8
        if nm not in ("Index1DBufferStreams", "Vertex1DBufferStreams"):
            p += 4
    open(dst, "wb").write(new)
    # validate
    s = spkmesh.Spk(dst)
    tab = skeleton_lookup.table(bytes(new))
    assert len(tab) == cnt + 1, (len(tab), cnt + 1)
    assert tab[new_idx] == (old_total, len(block)), (tab[new_idx], old_total, len(block))
    seg = bytes(new)[table_end + 8 + old_total:table_end + 8 + old_total + len(block)]
    names = skeleton_lookup.pivot_names(seg)[0]
    print(json.dumps({"src": src, "dst": dst, "new_sk_idx": new_idx,
                      "block_size": len(block), "bones": len(names),
                      "names_head": names[:10]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2], sys.argv[3]))
