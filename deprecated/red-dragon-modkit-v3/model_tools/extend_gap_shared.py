"""Alternative gap extension: make the new mesh share the donor's record range.

Only the table grows (one extra 12-byte entry), the record array is untouched.  If the engine
only needs "a table entry per mesh that has spatial data", this is enough and much less invasive
than appending records.

    python tools\\extend_gap_shared.py <in.spk> <out.spk> <new-mesh-index> <donor-substr>
"""
import struct
import sys

ROOT = r"D:\DeepSeek Harnees\WarGame Red Dragon"
sys.path.insert(0, ROOT + r"\tools")
import copy_mesh_v8 as V
import spkmesh

HDR_RECORDS = 204
HDR_ENTRIES = 216
ENT = 12


def parse_gap(gap):
    L = len(gap)
    entries = []
    k = 0
    while True:
        off = L - ENT - k * ENT
        if off < 0:
            break
        a, c, idx = struct.unpack_from("<III", gap, off)
        if c == 0 or c > 400 or a > 4_000_000:
            break
        entries.append((a, c, idx))
        if idx == 0:
            break
        k += 1
    entries.reverse()
    tstart = L - len(entries) * ENT
    return gap[:tstart], gap[tstart:], entries


def main():
    src, dst, new_index, donor_sub = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
    data = open(src, "rb").read()
    s = spkmesh.Spk(data=data)
    so, ss, _ = s.sections["SingleMaterialMeshes"]
    io = s.sections["Index1DBufferHeaders"][0]
    g0, gl = so + ss, io - (so + ss)
    records, table, entries = parse_gap(data[g0:io])
    by_id = {}
    for i, m in enumerate(s.meshes):
        if donor_sub.lower() in m.path.lower():
            by_id_donor = i
            break
    for e in entries:
        by_id[e[2]] = e
    d_start, d_cnt, _ = by_id[by_id_donor]
    new_gap = records + table + struct.pack("<III", d_start, d_cnt, new_index)
    delta = len(new_gap) - gl
    d = bytearray(data[:g0]) + bytearray(new_gap) + bytearray(data[g0 + gl:])
    at = g0 + gl
    pos = 52
    for nm in spkmesh.NAMES:
        o = struct.unpack_from("<I", d, pos)[0]
        if o >= at:
            struct.pack_into("<I", d, pos, o + delta)
        pos += 8
        if nm not in ("Index1DBufferStreams", "Vertex1DBufferStreams"):
            pos += 4
    for foff in (36, 40):
        v = struct.unpack_from("<I", d, foff)[0]
        if v >= at:
            struct.pack_into("<I", d, foff, v + delta)
    V.shift_header(d, at, delta)
    struct.pack_into("<I", d, HDR_ENTRIES, len(entries) + 1)
    struct.pack_into("<I", d, HDR_ENTRIES - 4, (len(entries) + 1) * ENT)
    struct.pack_into("<I", d, 12, len(d))
    open(dst, "wb").write(bytes(d))
    print("shared entry: donor #%d start=%d count=%d -> new id %d ; delta=%d"
          % (by_id_donor, d_start, d_cnt, new_index, delta))
    s2 = spkmesh.Spk(data=bytes(d))
    so2, ss2, _ = s2.sections["SingleMaterialMeshes"]
    io2 = s2.sections["Index1DBufferHeaders"][0]
    recs2, tab2, ent2 = parse_gap(bytes(d)[so2 + ss2:io2])
    print("reparsed: records=%d entries=%d (hdr %d) meshes=%d last=%s"
          % (len(recs2) // 28, len(ent2), struct.unpack_from("<I", d, HDR_ENTRIES)[0],
             len(s2.meshes), ent2[-1]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
