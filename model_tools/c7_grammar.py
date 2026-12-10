"""Extract token bit spans from the bit-flip probe and cross-reference with literal positions."""
import pickle
import re
import struct
import sys

ROOT = r"D:\DeepSeek Harnees\WarGame Red Dragon"
sys.path.insert(0, ROOT + r"\tools")
import lzplus

CORPUS = ROOT + r"\exported\c7_corpus.pkl"
BITS = ROOT + r"\exported\c7_bits.txt"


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
    lit_lo = 20 + d0 * 4
    lit_hi = d1 * 4
    nlit_slots = (lit_hi - lit_lo) // 2

    # token spans from the probe: consecutive bits affecting the same first symbol
    rows = []
    for ln in open(BITS, encoding="utf-8").read().splitlines()[2:]:
        m = re.match(r"\s*(\d+)\s+(-?\d+)\s+(-?\d+)", ln)
        if m:
            rows.append(tuple(int(x) for x in m.groups()))
    groups = []
    for bit, _ch, first in rows:
        if groups and groups[-1][2] == first:
            groups[-1][1] = bit
        else:
            groups.append([bit, bit, first])
    # fill in last element layout: [start, end, first, first_of_group]
    fixed = []
    for g in groups:
        fixed.append((g[0], g[1], g[2]))
    print("groups:", len(fixed))
    print("bit length histogram:", {})
    from collections import Counter
    hist = Counter(b - a + 1 for a, b, _f in fixed)
    print("span length histogram:", dict(sorted(hist.items())))

    def bitval(i):
        return (ctrl[i // 8] >> (i % 8)) & 1

    # literal marker positions (ramp decode)
    dec = lzplus.LzPlus()
    q = bytearray(p)
    for k in range(nlit_slots):
        struct.pack_into("<H", q, lit_lo + 2 * k, 0x4000 + k)
    out = list(struct.unpack("<%dH" % count, dec.decode(bytes(q), count, 2)))
    lit_pos = set()
    for i, v in enumerate(out):
        if 0x4000 <= v < 0x4000 + nlit_slots:
            lit_pos.add(i)
    print("literal positions (unique):", len(lit_pos))

    print("\nfirst 40 token spans: startbit..endbit (nbits) first_symbol literal? bits")
    for a, b, f in fixed[:40]:
        bits = "".join(str(bitval(i)) for i in range(a, b + 1))
        print("  %4d..%-4d (%2d) first=%-5d lit=%-5s bits=%s"
              % (a, b, b - a + 1, f, f in lit_pos, bits))

    # aggregate: for spans of each length, how often is the affected symbol a literal
    bylen = {}
    for a, b, f in fixed:
        n = b - a + 1
        bylen.setdefault(n, [0, 0])
        bylen[n][0] += 1
        if f in lit_pos:
            bylen[n][1] += 1
    print("\nspan length -> count, literal-fraction:")
    for n in sorted(bylen):
        c, l = bylen[n]
        print("  n=%-2d count=%-4d literal=%-4d (%.0f%%)" % (n, c, l, 100.0 * l / c))
    return 0


if __name__ == "__main__":
    sys.exit(main())
