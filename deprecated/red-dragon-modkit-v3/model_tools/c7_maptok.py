"""Map control bits to output symbols using small `count` values (decoder stops early).

For count=10 the output is only the 10 seed symbols.  count=11 adds the first token, etc.
Flipping a bit and seeing which symbol (>=10) changes reveals which bit belongs to which token.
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
    tag, _c, A, B, d0, d1 = struct.unpack_from("<IIIIHH", p, 0)
    ctrl_lo, ctrl_len = 20, d0 * 4
    dec = lzplus.LzPlus()

    def run(payload, cnt):
        q = bytearray(payload)
        struct.pack_into("<I", q, 4, cnt)
        return list(struct.unpack("<%dH" % cnt, dec.decode(bytes(q), cnt, 2)))

    base_cache = {}
    for cnt in range(10, 27):
        base_cache[cnt] = run(p, cnt)
    print("baseline symbols 10..25:", [hex(v) for v in base_cache[26][10:]])

    for cnt in (11, 12, 13, 14, 15, 17, 20, 25):
        base = base_cache[cnt]
        hits = []
        for i in range(0, ctrl_len * 8):
            q = bytearray(p)
            struct.pack_into("<I", q, 4, cnt)
            q[ctrl_lo + i // 8] ^= 1 << (i % 8)
            try:
                out = list(struct.unpack("<%dH" % cnt, dec.decode(bytes(q), cnt, 2)))
            except Exception:
                hits.append((i, "ERR"))
                continue
            changed = [k for k in range(cnt) if base[k] != out[k]]
            if changed:
                hits.append((i, changed))
        print("\ncount=%d -> %d bits have effect:" % (cnt, len(hits)))
        for i, ch in hits[:25]:
            print("   bit %-4d %s" % (i, ch))


if __name__ == "__main__":
    main()
