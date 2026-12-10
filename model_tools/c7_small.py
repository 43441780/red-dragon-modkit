"""Analyze a SMALL LZ+ payload end-to-end (few tokens => easy bit layout fitting)."""
import struct
import sys

ROOT = r"D:\DeepSeek Harnees\WarGame Red Dragon"
sys.path.insert(0, ROOT + r"\tools")
import lzplus
import spkmesh

DEC = lzplus.LzPlus()


def find_small():
    s = spkmesh.Spk(data=open(ROOT + r"\exported\_base_mesh.spk", "rb").read())
    best = None
    for i, m in enumerate(s.meshes):
        try:
            recs = s.subparts(m)
        except Exception:
            continue
        if not recs:
            continue
        try:
            off, size, cnt, typ = s.vbufs[recs[0][3]]
        except Exception:
            continue
        blob = s.vstream[off:off + size]
        if not blob.startswith(b"VBUF"):
            continue
        try:
            _base, subps = lzplus.split_vbuf_full(blob)
        except Exception:
            continue
        for k, (comp, flags, payload) in enumerate(subps):
            tag = int.from_bytes(payload[0:4], "little")
            cnt2 = int.from_bytes(payload[4:8], "little")
            if tag & 0x800000:
                continue
            if comp in (2, 6) and 40 <= cnt2 <= 120 and len(payload) < 200:
                cand = (cnt2, len(payload), comp, i, m.path, bytes(payload))
                if best is None or candidate_better(cand, best):
                    best = cand
    return best


def candidate_better(a, b):
    return (a[0], -a[1]) < (b[0], -b[1])


def main():
    cnt2, plen, comp, mi, path, payload = find_small()
    print("payload: count=%d len=%d comp=%d %s" % (cnt2, plen, comp, path))
    tag, count, A, B, d0, d1 = struct.unpack_from("<IIIIHH", payload, 0)
    print("header: tag=0x%08X count=%d A=%d B=%d d0=%d d1=%d" % (tag, count, A, B, d0, d1))
    elem = 1 if comp == 4 else 2
    out = struct.unpack("<%d%s" % (count, "H" if elem == 2 else "B"),
                        DEC.decode(payload, count, elem))
    print("output:", list(out))

    ctrl_lo = 20
    ctrl_hi = 20 + d0 * 4
    ctrl = payload[ctrl_lo:ctrl_hi]
    mts_lo = d1 * 4
    mts = payload[mts_lo:]
    print("ctrl=[%d,%d) %d bytes; match=[%d,%d) %d bytes"
          % (ctrl_lo, ctrl_hi, len(ctrl), mts_lo, len(payload), len(mts)))

    # verify tail seeds: zero last 2 bytes -> which symbol changes
    base = list(out)
    for back in range(2, min(22, len(ctrl)) + 1, 2):
        q = bytearray(payload)
        q[ctrl_hi - back:ctrl_hi - back + 2] = b"\0\0"
        try:
            o = list(struct.unpack("<%d%s" % (count, "H" if elem == 2 else "B"),
                                   DEC.decode(bytes(q), count, elem)))
            ch = [k for k in range(count) if base[k] != o[k]]
            print("  zero ctrl[-%2d:-%d] -> %s" % (back, back - 2, ch[:4]))
        except Exception:
            print("  zero ctrl[-%2d:-%d] -> ERR" % (back, back - 2))


if __name__ == "__main__":
    main()
