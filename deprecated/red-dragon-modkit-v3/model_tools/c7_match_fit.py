"""Fit the whole match-region layout: per-match offset/length fields.

Uses c7_match_bits.txt (bit -> nchanged, first symbol) plus the derived output to
classify each match's bits into offset and length fields.
"""
import pickle
import re
import struct
import sys

ROOT = r"D:\DeepSeek Harnees\WarGame Red Dragon"
sys.path.insert(0, ROOT + r"\tools")
import lzplus

CORPUS = ROOT + r"\exported\c7_corpus.pkl"


def main():
    corpus = pickle.load(open(CORPUS, "rb"))
    for r in corpus:
        p = r["payload"]
        tag, count, A, B, d0, d1 = struct.unpack_from("<IIIIHH", p, 0)
        if r["elem"] == 2 and 2000 < count < 8000 and A > 50 and B > 20:
            break
    p = bytes(r["payload"])
    count = r["count"]
    tag, _c, A, B, d0, d1 = struct.unpack_from("<IIIIHH", p, 0)
    ctrl = p[20:20 + d0 * 4]
    mlo = d1 * 4
    mts = p[mlo:]

    def cbit(i):
        return (ctrl[i // 8] >> (i % 8)) & 1

    def mbit(i):
        return (mts[i // 8] >> (i % 8)) & 1

    dec = lzplus.LzPlus()
    out = list(struct.unpack("<%dH" % count, dec.decode(p, count, 2)))

    ctrl_first = {}
    for ln in open(ROOT + r"\exported\c7_bits.txt", encoding="utf-8").read().splitlines()[2:]:
        m = re.match(r"\s*(\d+)\s+(-?\d+)\s+(-?\d+)", ln)
        if m:
            b, _ch, f = (int(x) for x in m.groups())
            ctrl_first[b] = f
    mb = {}
    for ln in open(ROOT + r"\exported\c7_match_bits.txt", encoding="utf-8"):
        a = ln.split()
        if len(a) == 3:
            b, n, f = (int(x) for x in a)
            mb[b] = (n, f)

    # token starts
    starts = []
    prev = 10
    for k in range(994):
        s = ctrl_first.get(10 + k)
        if s is None or s <= prev:
            s = prev
        starts.append(s)
        prev = s + 1
    toks = []
    for k in range(994):
        s = starts[k]
        e = starts[k + 1] if k + 1 < 994 else count
        toks.append((k, s, max(1, e - s), cbit(10 + k)))

    by_first = {}
    for b, (n, f) in mb.items():
        if f >= 0:
            by_first.setdefault(f, []).append((b, n))

    rows = []
    for k, s, L, typ in toks:
        if typ != 1:
            continue
        seg = out[s:s + L]
        offs = [s - q for q in range(0, s - L + 1) if out[q:q + L] == seg]
        bits = by_first.get(s, [])
        rows.append({"s": s, "L": L, "offs": offs, "bits": bits})
    print("matches:", len(rows))

    def vals(bits):
        return "".join(str(mbit(b)) for b, _n in bits)

    print("\n idx  s     L   offsets          bits(addr:nchg)                     off_bits len_bits")
    good = 0
    for i, r in enumerate(rows[:24]):
        small = [(b, n) for b, n in r["bits"] if n <= r["L"] + 1]
        big = [(b, n) for b, n in r["bits"] if n > r["L"] + 1]
        # offset from small bits LSB-first
        off_val = sum(mbit(b) << j for j, (b, _n) in enumerate(small))
        rows[i]["small"] = small
        rows[i]["big"] = big
        rows[i]["off_val"] = off_val
        ok = (off_val + 1) in r["offs"]
        good += ok
        print("  m%-3d %-5d %-3d %-16s %-34s %-14s %s %s"
              % (i, r["s"], r["L"], str(r["offs"][:3]), str([(b, n) for b, n in r["bits"][:6]]),
                 vals(small), "✓" if ok else ("offval+1=%d" % (off_val + 1)), vals(big)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
