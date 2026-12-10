"""Profile which engine instructions the LZ+ decoder executes (hot loops = entropy coder)."""
import collections
import pickle
import struct
import sys

from unicorn import UC_HOOK_CODE

ROOT = r"D:\DeepSeek Harnees\WarGame Red Dragon"
sys.path.insert(0, ROOT + r"\tools")
import lzplus_emu

CORPUS = ROOT + r"\exported\c7_corpus.pkl"


def main():
    corpus = pickle.load(open(CORPUS, "rb"))
    # u16 position payload, moderate size
    cand = None
    for r in corpus:
        if r["elem"] == 2 and 600 < r["count"] < 1700:
            cand = r
            break
    if cand is None:
        raise SystemExit("no candidate")
    payload = cand["payload"]
    count = cand["count"]
    print("payload len=%d count=%d comp=%d" % (len(payload), count, cand["comp"]))

    codec = lzplus_emu.Codec(quiet=True)
    counts = collections.Counter()

    def on_code(uc, address, size, user):
        counts[address] += 1

    codec.mu.hook_add(UC_HOOK_CODE, on_code, begin=lzplus_emu.IMAGE_BASE,
                      end=lzplus_emu.IMAGE_BASE + codec.size)
    out, dt = codec.decode(payload, count)
    print("decoded %d bytes in %.2fs, %d instructions" % (len(out), dt, sum(counts.values())))
    hot = counts.most_common(30)
    for addr, n in hot:
        print("  0x%06X  %8d  (%.1f%%)" % (addr, n, 100.0 * n / sum(counts.values())))


if __name__ == "__main__":
    main()
