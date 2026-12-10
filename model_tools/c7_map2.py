"""Fast payload map: one shared emulator, flip each byte, record which output symbols change."""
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
    raise SystemExit("no candidate")


def main():
    r = pick()
    p = bytes(r["payload"])
    count = r["count"]
    tag, _c, A, B, d0, d1 = struct.unpack_from("<IIIIHH", p, 0)
    print("count=%d A=%d B=%d d0=%d d1=%d len=%d elem=2" % (count, A, B, d0, d1, len(p)))
    dec = lzplus.LzPlus()
    base = dec.decode(p, count, 2)

    step = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    segs = []
    for off in range(20, len(p), step):
        q = bytearray(p)
        q[off] ^= 0x55
        try:
            out = dec.decode(bytes(q), count, 2)
        except Exception:
            segs.append((off, "ERR"))
            continue
        diffs = [i for i in range(0, len(base), 2) if base[i:i + 2] != out[i:i + 2]]
        if not diffs:
            segs.append((off, 0))
        else:
            segs.append((off, len(diffs)))
    # compress to runs of similar behaviour
    runs = []
    for off, n in segs:
        if runs and runs[-1][2] == n:
            runs[-1][1] = off
        else:
            runs.append([off, off, n])
    for a, b, n in runs:
        print("off %5d..%-5d : %s" % (a, b, n if n != "ERR" else "ERR"))
    print("\nseg1 guess [20,20+d0*4)=[20,%d), 2A=%d, d1=%d" % (20 + d0 * 4, 2 * A, d1))


if __name__ == "__main__":
    main()
