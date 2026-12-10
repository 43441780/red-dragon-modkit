"""Full bit-probe of the small payload: control + match regions, then layout summary."""
import struct
import sys

ROOT = r"D:\DeepSeek Harnees\WarGame Red Dragon"
sys.path.insert(0, ROOT + r"\tools")
import lzplus
import spkmesh

DEC = lzplus.LzPlus()


def get_payload():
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
                if best is None or (cnt2, -len(payload)) < (best[0], -best[1]):
                    best = (cnt2, len(payload), comp, bytes(payload))
    return best


def main():
    cnt2, plen, comp, payload = get_payload()
    tag, count, A, B, d0, d1 = struct.unpack_from("<IIIIHH", payload, 0)
    elem = 1 if comp == 4 else 2
    fmt = "<%d%s" % (count, "H" if elem == 2 else "B")
    ctrl_lo, ctrl_hi = 20, 20 + d0 * 4
    mts_lo = d1 * 4
    print("count=%d ctrl=%d..%d match=%d..%d" % (count, ctrl_lo, ctrl_hi, mts_lo, len(payload)))
    base = list(struct.unpack(fmt, DEC.decode(payload, count, elem)))

    def probe(lo, hi, label):
        res = {}
        for i in range((hi - lo) * 8):
            q = bytearray(payload)
            q[lo + i // 8] ^= 1 << (i % 8)
            try:
                o = list(struct.unpack(fmt, DEC.decode(bytes(q), count, elem)))
            except Exception:
                res[i] = None
                continue
            diffs = [k for k in range(count) if base[k] != o[k]]
            res[i] = (len(diffs), diffs[0] if diffs else -1)
        print("\n%s bit -> (nchanged, first):" % label)
        for i in sorted(res):
            print("  %5d %s" % (i, res[i]))
        return res

    probe(ctrl_lo, ctrl_hi, "ctrl")
    probe(mts_lo, len(payload), "match")


if __name__ == "__main__":
    main()
