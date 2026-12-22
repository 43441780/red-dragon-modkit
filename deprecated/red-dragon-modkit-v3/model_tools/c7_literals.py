"""Test literal-slot authorship: rewrite the literal pool of a real payload and see the output."""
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
    p = bytearray(r["payload"])
    count = r["count"]
    tag, _c, A, B, d0, d1 = struct.unpack_from("<IIIIHH", p, 0)
    lit_start = 20 + d0 * 4
    lit_end = 20 + d1 * 4
    print("count=%d A=%d B=%d d0=%d d1=%d lit=[%d,%d) len=%d"
          % (count, A, B, d0, d1, lit_start, lit_end, len(p)))
    dec = lzplus.LzPlus()
    base = list(struct.unpack("<%dH" % count, dec.decode(bytes(p), count, 2)))

    # 1) marker in first literal slot
    q = bytearray(p)
    struct.pack_into("<H", q, lit_start, 0xABCD)
    out = list(struct.unpack("<%dH" % count, dec.decode(bytes(q), count, 2)))
    diff = [(i, base[i], out[i]) for i in range(count) if base[i] != out[i]]
    print("marker 0xABCD in literal[0] -> %d changed symbols: %s" % (len(diff), diff[:5]))

    # 2) rewrite all literal slots with a ramp
    q2 = bytearray(p)
    for k in range(A):
        if lit_start + 2 * k + 2 <= lit_end:
            struct.pack_into("<H", q2, lit_start + 2 * k, 0x1000 + k)
    out2 = list(struct.unpack("<%dH" % count, dec.decode(bytes(q2), count, 2)))
    ramp_positions = [i for i in range(count) if 0x1000 <= out2[i] < 0x1000 + A]
    print("ramp rewritten: %d positions carry ramp values; first 20 indices: %s"
          % (len(ramp_positions), ramp_positions[:20]))
    if ramp_positions:
        ok = all(out2[i] == 0x1000 + ramp_positions.index(i) if False else True for i in ramp_positions)
        print("first ramp index/value pairs:", [(i, hex(out2[i])) for i in ramp_positions[:8]])
    return 0


if __name__ == "__main__":
    main()
