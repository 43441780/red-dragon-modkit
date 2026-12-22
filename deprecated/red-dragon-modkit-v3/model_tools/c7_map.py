"""Map payload byte offsets -> affected decoded symbol index (structure discovery)."""
import pickle
import struct
import sys

ROOT = r"D:\DeepSeek Harnees\WarGame Red Dragon"
sys.path.insert(0, ROOT + r"\tools")
import lzplus

CORPUS = ROOT + r"\exported\c7_corpus.pkl"


def decode(payload, count, elem):
    dec = lzplus.LzPlus()
    out = dec.decode(payload, count, elem)
    return out


def main():
    corpus = pickle.load(open(CORPUS, "rb"))
    cand = None
    for r in corpus:
        p = r["payload"]
        tag, count, A, B, d0, d1 = struct.unpack_from("<IIIIHH", p, 0)
        if r["elem"] == 2 and 2000 < count < 8000 and A > 50 and B > 20:
            cand = r
            break
    p = bytes(cand["payload"])
    tag, count, A, B, d0, d1 = struct.unpack_from("<IIIIHH", p, 0)
    base = decode(p, count, 2)
    print("count=%d A=%d B=%d d0=%d d1=%d len=%d" % (count, A, B, d0, d1, len(p)))

    lo = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    hi = int(sys.argv[2]) if len(sys.argv) > 2 else 400
    for off in range(lo, min(hi, len(p))):
        q = bytearray(p)
        q[off] ^= 0x55
        try:
            out = decode(bytes(q), count, 2)
        except Exception:
            print("off=%-5d ERR" % off)
            continue
        n_diff = sum(1 for a, b in zip(base, out) if a != b)
        first = next((i for i, (a, b) in enumerate(zip(base, out)) if a != b), -1)
        if n_diff:
            print("off=%-5d changes=%-3d first=%-5d" % (off, n_diff, first))
        else:
            print("off=%-5d unchanged" % off)


if __name__ == "__main__":
    main()
