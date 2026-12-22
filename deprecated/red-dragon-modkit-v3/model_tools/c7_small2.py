"""Probe a small comp=2 (position) payload: ctrl + match bit flips, tokenization, offsets."""
import re
import struct
import sys

ROOT = r"D:\DeepSeek Harnees\WarGame Red Dragon"
sys.path.insert(0, ROOT + r"\tools")
import lzplus
import spkmesh

DEC = lzplus.LzPlus()


def get_payload():
    s = spkmesh.Spk(data=open(ROOT + r"\exported\_base_mesh.spk", "rb").read())
    cands = []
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
        for comp, flags, payload in subps:
            tag = int.from_bytes(payload[0:4], "little")
            cnt2 = int.from_bytes(payload[4:8], "little")
            if tag & 0x800000:
                continue
            if comp == 2 and 40 <= cnt2 <= 120 and len(payload) < 200:
                cands.append((cnt2, len(payload), bytes(payload)))
    cands.sort()
    return cands[0] if cands else None


def main():
    cnt2, plen, payload = get_payload()
    tag, count, A, B, d0, d1 = struct.unpack_from("<IIIIHH", payload, 0)
    print("count=%d len=%d tag=0x%08X A=%d B=%d d0=%d d1=%d"
          % (count, plen, tag, A, B, d0, d1))
    fmt = "<%dH" % count
    ctrl_lo, ctrl_hi = 20, 20 + d0 * 4
    mts_lo = d1 * 4
    print("ctrl=[%d,%d)=%dB  match=[%d,%d)=%dB"
          % (ctrl_lo, ctrl_hi, ctrl_hi - ctrl_lo, mts_lo, len(payload), len(payload) - mts_lo))
    base = list(struct.unpack(fmt, DEC.decode(payload, count, 2)))
    print("output:", base)

    def probe(lo, hi):
        res = {}
        for i in range((hi - lo) * 8):
            q = bytearray(payload)
            q[lo + i // 8] ^= 1 << (i % 8)
            try:
                o = list(struct.unpack(fmt, DEC.decode(bytes(q), count, 2)))
            except Exception:
                res[i] = None
                continue
            diffs = [k for k in range(count) if base[k] != o[k]]
            res[i] = (len(diffs), diffs[0] if diffs else -1)
        return res

    ctrl = probe(ctrl_lo, ctrl_hi)
    mts = probe(mts_lo, len(payload))

    print("\nctrl bits with effect (bit:nchg:first):")
    print([(i, v[0], v[1]) for i, v in sorted(ctrl.items()) if v and v[1] >= 0])
    print("\nmatch bits with effect (bit:nchg:first):")
    print([(i, v[0], v[1]) for i, v in sorted(mts.items()) if v and v[1] >= 0])


if __name__ == "__main__":
    main()
