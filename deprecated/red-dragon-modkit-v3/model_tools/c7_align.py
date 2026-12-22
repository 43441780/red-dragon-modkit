"""Align the control bitstream with the derived token sequence to find the bit order.

We know (from marker experiments) exactly which output symbols are literals.  That gives the
token type sequence (0=literal, 1=match).  Then we test candidate bit orders of the control
region and pick the one that reproduces the sequence.
"""
import pickle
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
    lit_lo = 20 + d0 * 4
    lit_hi = d1 * 4
    nslots = (lit_hi - lit_lo) // 2
    print("count=%d ctrl=%d bytes slots=%d" % (count, len(ctrl), nslots))

    dec = lzplus.LzPlus()
    base = list(struct.unpack("<%dH" % count, dec.decode(p, count, 2)))
    q = bytearray(p)
    for k in range(nslots):
        struct.pack_into("<H", q, lit_lo + 2 * k, 0x1000 + k)
    out = list(struct.unpack("<%dH" % count, dec.decode(bytes(q), count, 2)))

    # literal positions: expected marker k appears in order; accept only where value actually changed
    lit_pos = []
    k = 0
    for i in range(count):
        if k < nslots and out[i] == 0x1000 + k and out[i] != base[i]:
            lit_pos.append(i)
            k += 1
    print("literal positions resolved: %d (expected %d)" % (len(lit_pos), nslots))

    # build token bit sequence by walking output from symbol 10
    litset = set(lit_pos)
    seq = []
    i = 10
    while i < count:
        if i in litset:
            seq.append(0)
            i += 1
        else:
            seq.append(1)
            j = i + 1
            while j < count and j not in litset:
                j += 1
            i = j
    seq = "".join(str(b) for b in seq)
    print("token sequence: %d bits, sample=%s" % (len(seq), seq[:60]))

    def bits(order):
        if order == "asc_lsb":
            idx = range(len(ctrl) * 8)
        elif order == "asc_msb":
            idx = [byte * 8 + (7 - bit) for byte in range(len(ctrl)) for bit in range(8)]
        elif order == "desc_lsb":
            idx = range(len(ctrl) * 8 - 1, -1, -1)
        elif order == "desc_msb":
            idx = [byte * 8 + (7 - bit) for byte in range(len(ctrl)) for bit in range(8)][::-1]
        elif order == "byte_rev_lsb":
            idx = [byte * 8 + bit for byte in range(len(ctrl) - 1, -1, -1) for bit in range(8)]
        elif order == "byte_rev_msb":
            idx = [byte * 8 + (7 - bit) for byte in range(len(ctrl) - 1, -1, -1) for bit in range(8)]
        else:
            raise SystemExit(order)
        return "".join(str((ctrl[i // 8] >> (i % 8)) & 1) for i in idx)

    print("\norder            offset  agreement(prefix)")
    best = None
    for order in ("asc_lsb", "asc_msb", "desc_lsb", "desc_msb", "byte_rev_lsb", "byte_rev_msb"):
        s = bits(order)
        for off in range(0, 40):
            n = 0
            while n < len(seq) and off + n < len(s) and s[off + n] == seq[n]:
                n += 1
            if best is None or n > best[0]:
                best = (n, order, off)
            if n > 50:
                print("%-14s %-6d %d" % (order, off, n))
    print("best:", best, "of", len(seq))
    return 0


if __name__ == "__main__":
    sys.exit(main())
