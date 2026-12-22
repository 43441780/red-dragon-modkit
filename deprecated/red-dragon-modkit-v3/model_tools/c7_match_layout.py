"""Crack the match-region field layout: match (offset,length) vs bit positions.

Inputs:
  exported\\c7_bits.txt         bit -> first affected output symbol (control stream)
  exported\\c7_match_bits.txt   bit -> changes/first symbol (match region)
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

    def bitval(i):
        return (ctrl[i // 8] >> (i % 8)) & 1

    dec = lzplus.LzPlus()
    out = list(struct.unpack("<%dH" % count, dec.decode(p, count, 2)))

    ctrl_first = {}
    for ln in open(ROOT + r"\exported\c7_bits.txt", encoding="utf-8").read().splitlines()[2:]:
        m = re.match(r"\s*(\d+)\s+(-?\d+)\s+(-?\d+)", ln)
        if m:
            b, _ch, f = (int(x) for x in m.groups())
            ctrl_first[b] = f
    match_bits = {}
    for ln in open(ROOT + r"\exported\c7_match_bits.txt", encoding="utf-8"):
        a = ln.split()
        if len(a) == 3:
            b, n, f = (int(x) for x in a)
            match_bits[b] = (n, f)

    # token starts: token k is bit 10+k, starts at ctrl_first[10+k]
    ntok = 994
    starts = []
    for k in range(ntok):
        f = ctrl_first.get(10 + k)
        starts.append(f if f is not None else None)
    # enforce monotone: if not increasing, interpolate from previous + 1
    fixed = []
    prev = 10
    for k in range(ntok):
        s = starts[k]
        if s is None or s <= prev:
            s = prev
        fixed.append(s)
        prev = s + 1
    starts = fixed

    rows = []
    for k in range(ntok):
        s = starts[k]
        e = starts[k + 1] if k + 1 < ntok else count
        L = max(1, e - s)
        typ = bitval(10 + k)
        rows.append((k, s, L, typ))
    print("tokens=%d literal=%d match=%d covered_end=%d"
          % (len(rows), sum(1 for r in rows if r[3] == 0), sum(1 for r in rows if r[3] == 1),
             rows[-1][1] + rows[-1][2]))

    # match bits grouped by first symbol
    by_first = {}
    for b, (n, f) in match_bits.items():
        if f >= 0:
            by_first.setdefault(f, []).append((b, n))

    print("\nfirst matches: start,len, offset candidates, match-region bits (bit:nchanged)")
    mcount = 0
    for k, s, L, typ in rows:
        if typ != 1:
            continue
        seg = out[s:s + L]
        cands = []
        for q in range(0, s - L + 1):
            if out[q:q + L] == seg:
                cands.append(s - q)
        bits = by_first.get(s, [])
        print("  m%-4d s=%-5d L=%-3d offs=%-18s bits=%s"
              % (mcount, s, L, str(cands[:4]), [(b, n) for b, n in bits[:10]]))
        mcount += 1
        if mcount >= 30:
            break
    return 0


if __name__ == "__main__":
    sys.exit(main())
