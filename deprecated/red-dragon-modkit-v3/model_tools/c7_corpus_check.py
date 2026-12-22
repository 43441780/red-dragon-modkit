"""Cross-check our pure-Python LZ+ decoder against the engine decoder on the corpus.

    python tools\\c7_corpus_check.py

Reports per-variant coverage (lane count N, element size, comp) and fails loudly if any
of the 120 cached payloads decodes differently from the engine.
"""
import pickle
import struct
import sys

ROOT = r"D:\DeepSeek Harnees\WarGame Red Dragon"
sys.path.insert(0, ROOT + r"\tools")
import c7_decode
import lzplus


def main():
    corpus = pickle.load(open(ROOT + r"\exported\c7_corpus.pkl", "rb"))
    dec = lzplus.LzPlus()
    ok = bad = 0
    seen = {}
    fails = []
    for r in corpus:
        n = r["payload"][2] & 0x3F
        key = (n, r["elem"], r["comp"])
        seen[key] = seen.get(key, 0) + 1
        try:
            mine = c7_decode.decode(r["payload"], r["elem"])
            ref = dec.decode(r["payload"], r["count"], r["elem"])
            ref = list(ref) if r["elem"] == 1 else list(struct.unpack("<%dH" % r["count"], ref))
            if mine == ref:
                ok += 1
                continue
            first = next((i for i in range(min(len(mine), len(ref))) if mine[i] != ref[i]), None)
            fails.append((r["mesh"], n, r["elem"], r["comp"], "diff@%s" % first))
        except Exception as e:
            fails.append((r["mesh"], n, r["elem"], r["comp"], str(e)))
        bad += 1
    print("variants (N, elem, comp):", dict(sorted(seen.items())))
    print("corpus coverage: ok=%d bad=%d (total %d)" % (ok, bad, len(corpus)))
    for f in fails[:10]:
        print("  fail:", f)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
