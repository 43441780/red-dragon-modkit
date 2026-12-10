"""Derive the token sequence of a real payload and correlate it with control-stream bits.

1. Rewrite the literal pool with distinct markers, decode, and read back which output
   positions carry which literal -> literal token positions.
2. Gaps between literal positions are LZ matches: length = gap size, source offset found by
   locating where the first copied value appeared.
3. Read exported\\c7_bits.txt (bit flip probe) and group bits by the first output symbol they
   affect -> per-token bit span.
"""
import pickle
import re
import struct
import sys

ROOT = r"D:\DeepSeek Harnees\WarGame Red Dragon"
sys.path.insert(0, ROOT + r"\tools")
import lzplus

CORPUS = ROOT + r"\exported\c7_corpus.pkl"
BITS = ROOT + r"\exported\c7_bits.txt"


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
    lit_lo = 20 + d0 * 4
    lit_hi = d1 * 4                      # observed: match section starts at d1*4 (absolute)
    nlit = (lit_hi - lit_lo) // 2
    print("count=%d A=%d B=%d d0=%d d1=%d lit=[%d,%d) slots=%d"
          % (count, A, B, d0, d1, lit_lo, lit_hi, nlit))

    dec = lzplus.LzPlus()
    q = bytearray(p)
    for k in range(nlit):
        struct.pack_into("<H", q, lit_lo + 2 * k, 0x1000 + k)
    out = list(struct.unpack("<%dH" % count, dec.decode(bytes(q), count, 2)))

    pos_of_lit = {}
    lit_positions = []
    for i, v in enumerate(out):
        if 0x1000 <= v < 0x1000 + nlit:
            k = v - 0x1000
            if k not in pos_of_lit:
                pos_of_lit[k] = i
                lit_positions.append((i, k))
    print("literal positions found: %d (expected %d)" % (len(lit_positions), nlit))
    print("first 12:", lit_positions[:12])
    # consistent order check (pool order == token order)
    ks = [k for _i, k in lit_positions]
    inorder = ks == sorted(ks)
    print("literal order == pool order:", inorder)

    # build token list: literal tokens at lit positions, matches fill gaps
    tokens = []
    pos = 0
    li = 0
    while pos < count:
        if li < len(lit_positions) and lit_positions[li][0] == pos:
            tokens.append(("lit", pos, 1))
            pos += 1
            li += 1
        else:
            nxt = lit_positions[li][0] if li < len(lit_positions) else count
            length = nxt - pos
            srcval = out[pos]
            srcpos = None
            for i2 in range(pos):
                if out[i2] == srcval:
                    srcpos = i2
                    break
            off = pos - srcpos if srcpos is not None else None
            tokens.append(("match", pos, length, off))
            pos = nxt
    n_lit = sum(1 for t in tokens if t[0] == "lit")
    n_match = sum(1 for t in tokens if t[0] == "match")
    print("tokens derived: %d (literals=%d, matches=%d); header A=%d B=%d"
          % (len(tokens), n_lit, n_match, A, B))
    mlen = [t[2] for t in tokens if t[0] == "match"]
    print("match lengths: n=%d min=%d max=%d avg=%.2f"
          % (len(mlen), min(mlen), max(mlen), sum(mlen) / len(mlen)))
    offs = [t[3] for t in tokens if t[0] == "match" and t[3] is not None]
    print("offsets: min=%s max=%s" % (min(offs), max(offs)))
    print("first 24 tokens:", tokens[:24])

    # correlate with bit probe
    rows = []
    for ln in open(BITS, encoding="utf-8").read().splitlines()[2:]:
        m = re.match(r"\s*(\d+)\s+(-?\d+)\s+(-?\d+)", ln)
        if m:
            rows.append(tuple(int(x) for x in m.groups()))
    segs = []
    for bit, ch, first in rows:
        if segs and segs[-1][2] == first:
            segs[-1][1] = bit
        else:
            segs.append([bit, bit, first])
    print("\nbit segments: %d (first 14: %s)" % (len(segs), [(a, b, f) for a, b, f in segs[:14]]))
    # map segments to tokens by first output position
    tok_at = {t[1]: t for t in tokens}
    print("\nseg -> token:")
    for a, b, first in segs[:30]:
        t = tok_at.get(first)
        print("  bits %4d..%-4d (n=%d) first=%d token=%s" % (a, b, b - a + 1, first, t))
    return 0


if __name__ == "__main__":
    sys.exit(main())
