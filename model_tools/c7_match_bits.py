"""Bit-level probe of the MATCH region: flip each bit, record the first output symbol affected.

Match tokens consume no control bits, so their data must live in the match region
[d1*4, end).  Flipping a bit there and observing the first changed symbol tells us which
match record that bit belongs to (matches are applied in output order).
"""
import pickle
import struct
import sys

ROOT = r"D:\DeepSeek Harnees\WarGame Red Dragon"
sys.path.insert(0, ROOT + r"\tools")
import lzplus

CORPUS = ROOT + r"\exported\c7_corpus.pkl"


def pick():
    corpus = pickle.load(open(CORPUS, "rb"))
    for r in corpus:
        p = r["payload"]
        tag, count, A, B, d0, d1 = struct.unpack_from("<IIIIHH", p, 0)
        if r["elem"] == 2 and 2000 < count < 8000 and A > 50 and B > 20:
            return r
    raise SystemExit("none")


def main():
    r = pick()
    p = bytes(r["payload"])
    count = r["count"]
    tag, _c, A, B, d0, d1 = struct.unpack_from("<IIIIHH", p, 0)
    mlo, mhi = d1 * 4, len(p)
    print("count=%d match region=[%d,%d) = %d bytes" % (count, mlo, mhi, mhi - mlo))
    dec = lzplus.LzPlus()
    base = list(struct.unpack("<%dH" % count, dec.decode(p, count, 2)))

    nb = (mhi - mlo) * 8
    out = []
    for i in range(nb):
        q = bytearray(p)
        q[mlo + i // 8] ^= 1 << (i % 8)
        try:
            res = list(struct.unpack("<%dH" % count, dec.decode(bytes(q), count, 2)))
            diffs = [k for k in range(count) if base[k] != res[k]]
            out.append((i, len(diffs), diffs[0] if diffs else -1))
        except Exception:
            out.append((i, -1, -1))
    with open(ROOT + r"\exported\c7_match_bits.txt", "w", encoding="utf-8") as fh:
        for i, n, f in out:
            fh.write("%d %d %d\n" % (i, n, f))
    # summarize runs: bit -> (first symbol)
    print("bit  nchanged first")
    prev = None
    for i, n, f in out:
        key = (n, f)
        if key != prev:
            print("  %5d  n=%-6d first=%d" % (i, n, f))
            prev = key

if __name__ == "__main__":
    main()
