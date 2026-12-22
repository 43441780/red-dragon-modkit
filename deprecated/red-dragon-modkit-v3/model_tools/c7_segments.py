"""Analyze the segment layout of real LZ+ payloads."""
import pickle
import struct

import numpy as np

ROOT = r"D:\DeepSeek Harnees\WarGame Red Dragon"
CORPUS = ROOT + r"\exported\c7_corpus.pkl"


def main():
    corpus = pickle.load(open(CORPUS, "rb"))
    print("records:", len(corpus))
    rows = []
    for r in corpus:
        p = r["payload"]
        tag, count, A, B, d0, d1 = struct.unpack_from("<IIIIHH", p, 0)
        n = len(p)
        rows.append((n, tag, count, A, B, d0, d1, r["comp"], r["elem"]))
    rows.sort(key=lambda x: x[0])
    for n, tag, count, A, B, d0, d1, comp, elem in rows[:6] + rows[-6:]:
        seg1 = d0 * 4
        seg2 = 2 * A
        seg3 = n - 20 - seg1 - seg2
        print("len=%-6d tag=0x%08X count=%-6d A=%-6d B=%-6d d0=%-6d d1=%-6d seg1=%-6d seg2=%-6d seg3=%-6d seg3/B=%s"
              % (n, tag, count, A, B, d0, d1, seg1, seg2, seg3,
                 round(seg3 / B, 3) if B else "-"))
    # statistics over all
    seg3ok = 0
    bad = []
    for n, tag, count, A, B, d0, d1, comp, elem in rows:
        seg3 = n - 20 - 2 * A
        if seg3 < 0:
            bad.append((n, count, A, B, d0, d1))
        else:
            seg3ok += 1
    print("\npayloads where 20+2A <= len:", seg3ok, "bad:", len(bad))


if __name__ == "__main__":
    main()
