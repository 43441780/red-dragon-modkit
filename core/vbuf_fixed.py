"""Fixed-length position blocks (tag 0x00901401): parse and rebuild.

Layout (from docs/SUBP_CODEC.md, verified against the 19 shipped raw buffers):

    +20 u32 tag = 0x00901401
    +24 u32 count
    +28 u16 scale            (32767)
    +30 f32 bbox[6]          (lo.xyz, hi.xyz)
    +54 u16 pad
    +56 n*3 i16              quantised positions (base-table deltas)

`pos = lo + q * (hi - lo) / scale`, with q accumulated through the VBUF base table.

    python core\\vbuf_fixed.py [mesh-substr]
"""
import os
import struct
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lzplus
import spkmesh

TAG_FIXED_POS = 0x00901401


def parse(payload):
    tag, count = struct.unpack_from("<II", payload, 0)
    if tag != TAG_FIXED_POS:
        raise ValueError("not a fixed position block: 0x%08X" % tag)
    if (count - 14) % 3:
        raise ValueError("count %d is not 3n+14" % count)
    n = (count - 14) // 3
    scale = struct.unpack_from("<H", payload, 8)[0]
    bbox = np.frombuffer(payload[10:34], dtype="<f4").astype(np.float64)
    body = np.frombuffer(payload[36:36 + 6 * n], dtype="<i2").astype(np.int64).reshape(n, 3)
    return {"count": count, "n": n, "scale": scale, "bbox": bbox, "deltas": body}


def build(n, scale, bbox, deltas):
    out = bytearray()
    out += struct.pack("<II", TAG_FIXED_POS, 3 * n + 14)
    out += struct.pack("<H", scale)
    out += struct.pack("<6f", *[float(x) for x in bbox])
    out += struct.pack("<H", 0)
    out += np.asarray(deltas, dtype="<i2").tobytes()
    return bytes(out)


def positions(parsed, bases_raw):
    """Reconstruct world positions (delegates to the validated lzplus helper).

    The fixed-format payload stores the mask and bbox as plain fields where the
    variable-length stream keeps 14 header symbols, so they are put back in front.
    """
    head = struct.pack("<H", parsed["scale"]) + struct.pack("<6f", *[float(x) for x in parsed["bbox"]])
    head += b"\0\0"
    body = head + np.asarray(parsed["deltas"], dtype="<i2").tobytes()
    pos, scale, bbox, q = lzplus.decode_positions(body, bases_raw, parsed["n"])
    return pos, q


def find_raw_sample(pack, needle=""):
    """First VBUF whose position SUBP uses the fixed-length tag."""
    for m in pack.meshes:
        if needle and needle.lower() not in m.path.lower():
            continue
        for rec in pack.subparts(m):
            vb = rec[3]
            blob = pack.vstream[pack.vbufs[vb][0]:pack.vbufs[vb][0] + pack.vbufs[vb][1]]
            base, subps = lzplus.split_vbuf_full(blob)
            if subps and struct.unpack_from("<I", subps[0][2], 0)[0] == TAG_FIXED_POS:
                return m, vb, blob, base, subps
    return None


def main():
    needle = sys.argv[1] if len(sys.argv) > 1 else "asie_hetre_01_feuilles"
    blob = open(ROOT + r"\exported\_base_mesh.spk", "rb").read()
    pack = spkmesh.Spk(data=blob)
    hit = find_raw_sample(pack, needle)
    if hit is None:
        raise SystemExit("no fixed-format sample for %r" % needle)
    m, vb, vblob, base, subps = hit
    print("mesh %s  vbuf=%d  %d bytes, %d SUBP" % (m.path, vb, len(vblob), len(subps)))
    print("  tags:", [hex(struct.unpack_from('<I', p, 0)[0]) for _c, _f, p in subps])
    p = parse(subps[0][2])
    print("  parsed: n=%d count=%d scale=%d bbox=%s" % (p["n"], p["count"], p["scale"],
                                                        np.round(p["bbox"], 2)))
    tag, bcount, *_ = lzplus.head(base)
    bases_raw = lzplus.LzPlus().decode(base, bcount, 1)
    pos, q = positions(p, bases_raw)
    print("  positions: min=%s max=%s" % (np.round(pos.min(0), 1), np.round(pos.max(0), 1)))

    rebuilt = build(p["n"], p["scale"], p["bbox"], p["deltas"])
    same = rebuilt == subps[0][2]
    print("  rebuild byte-identical:", same, "(%d vs %d bytes)" % (len(rebuilt), len(subps[0][2])))
    p2 = parse(rebuilt)
    pos2, _ = positions(p2, bases_raw)
    print("  round trip max|pos diff| = %.6f" % float(np.abs(pos2 - pos).max()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
