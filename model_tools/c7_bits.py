"""Bit-level probe of the LZ+ control stream: flip single bits, watch which symbol changes.

    python tools\\c7_bits.py [maxbits]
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
    ctrl_lo, ctrl_hi = 20, 20 + d0 * 4
    print("count=%d A=%d B=%d ctrl=[%d,%d) len=%d" % (count, A, B, ctrl_lo, ctrl_hi, len(p)))
    dec = lzplus.LzPlus()
    base = list(struct.unpack("<%dH" % count, dec.decode(p, count, 2)))

    limit = int(sys.argv[1]) if len(sys.argv) > 1 else (ctrl_hi - ctrl_lo) * 8
    results = []
    for i in range(limit):
        byte = ctrl_lo + i // 8
        bit = i % 8
        q = bytearray(p)
        q[byte] ^= (1 << bit)
        try:
            out = list(struct.unpack("<%dH" % count, dec.decode(bytes(q), count, 2)))
        except Exception:
            results.append((i, -1, -1))
            continue
        diffs = [k for k in range(count) if base[k] != out[k]]
        results.append((i, len(diffs), diffs[0] if diffs else -2))

    print("bit  changes  first_symbol")
    for i, n, first in results:
        print("%4d  %7d  %6d" % (i, n, first))


if __name__ == "__main__":
    main()
