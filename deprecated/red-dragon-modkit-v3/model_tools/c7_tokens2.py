"""Reconstruct the token sequence from the bit-flip probe (bit j -> first affected symbol)."""
import pickle
import re
import struct
import sys

ROOT = r"D:\DeepSeek Harnees\WarGame Red Dragon"
BITS = ROOT + r"\exported\c7_bits.txt"


def main():
    corpus = pickle.load(open(ROOT + r"\exported\c7_corpus.pkl", "rb"))
    for r in corpus:
        p = r["payload"]
        tag, count, A, B, d0, d1 = struct.unpack_from("<IIIIHH", p, 0)
        if r["elem"] == 2 and 2000 < count < 8000 and A > 50 and B > 20:
            break
    p = bytes(r["payload"])
    count = r["count"]
    tag, _c, A, B, d0, d1 = struct.unpack_from("<IIIIHH", p, 0)
    ctrl = p[20:20 + d0 * 4]
    first = {}
    for ln in open(BITS, encoding="utf-8").read().splitlines()[2:]:
        m = re.match(r"\s*(\d+)\s+(-?\d+)\s+(-?\d+)", ln)
        if m:
            bit, _ch, f = (int(x) for x in m.groups())
            first[bit] = f

    def bitval(i):
        return (ctrl[i // 8] >> (i % 8)) & 1

    # tokens: token index t uses bit 10+t; its output starts at first[10+t]
    toks = []
    t = 0
    while 10 + t in first:
        b = 10 + t
        f = first[b]
        if f < 0:
            t += 1
            continue
        toks.append((b, f, bitval(b)))
        t += 1
    print("bits mapped: %d; usable tokens: %d" % (len(first), len(toks)))
    # derive lengths from next token start
    recs = []
    for i, (b, f, v) in enumerate(toks):
        nxt = toks[i + 1][1] if i + 1 < len(toks) else count
        recs.append((b, f, v, nxt - f))
    nlit = sum(1 for r in recs if r[2] == 0)
    nmat = sum(1 for r in recs if r[2] == 1)
    covered = recs[-1][1] + recs[-1][3] if recs else 0
    print("tokens: %d (bit0=%d, bit1=%d); symbols covered up to %d / %d"
          % (len(recs), nlit, nmat, covered, count))
    lits = [r for r in recs if r[2] == 0]
    mats = [r for r in recs if r[2] == 1]
    print("literal tokens: %d (pool slots ~528)" % len(lits))
    print("match tokens: %d; lengths: min=%d max=%d avg=%.2f"
          % (len(mats), min(r[3] for r in mats), max(r[3] for r in mats),
             sum(r[3] for r in mats) / len(mats)))
    print("first 30:", [(r[1], r[2], r[3]) for r in recs[:30]])


if __name__ == "__main__":
    main()
