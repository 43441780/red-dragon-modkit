"""Locate the literal pool inside real LZ+ payloads by byte mutation + decode diff."""
import pickle
import struct

ROOT = r"D:\DeepSeek Harnees\WarGame Red Dragon"
sys_path = ROOT + r"\tools"
import sys
sys.path.insert(0, sys_path)
import lzplus

CORPUS = ROOT + r"\exported\c7_corpus.pkl"


def decode(payload, count, elem):
    dec = lzplus.LzPlus()
    out = dec.decode(payload, count, elem)
    return list(struct.unpack("<%d%s" % (count, "H" if elem == 2 else "B"), out))


def main():
    corpus = pickle.load(open(CORPUS, "rb"))
    # pick a medium u16 position record with A/B known
    cand = None
    for r in corpus:
        p = r["payload"]
        tag, count, A, B, d0, d1 = struct.unpack_from("<IIIIHH", p, 0)
        if r["elem"] == 2 and 2000 < count < 8000 and A > 50 and B > 20:
            cand = r
            break
    if cand is None:
        print("no candidate")
        return
    p = bytearray(cand["payload"])
    tag, count, A, B, d0, d1 = struct.unpack_from("<IIIIHH", p, 0)
    print("count=%d A=%d B=%d d0=%d d1=%d len=%d elem=%d comp=%d"
          % (count, A, B, d0, d1, len(p), cand["elem"], cand["comp"]))
    base = decode(bytes(p), count, 2)
    print("baseline head:", base[:12])

    # flip bytes at a few candidate offsets, see how many output symbols change
    for off in (20, 20 + 2 * A - 2, 20 + 2 * A, 20 + d0 * 4, 20 + A * 2 + d0 * 4, len(p) - 2):
        if off < 20 or off + 1 >= len(p):
            continue
        q = bytearray(p)
        q[off] ^= 0x55
        try:
            out = decode(bytes(q), count, 2)
        except Exception as e:
            print("off=%-6d -> ERR %s" % (off, e))
            continue
        diff = sum(1 for a, b in zip(base, out) if a != b)
        first = next((i for i, (a, b) in enumerate(zip(base, out)) if a != b), -1)
        print("flip @%-6d -> %d/%d symbols changed, first at %d (%s -> %s)"
              % (off, diff, count, first,
                 base[first] if first >= 0 else "-", out[first] if first >= 0 else "-"))


if __name__ == "__main__":
    main()
