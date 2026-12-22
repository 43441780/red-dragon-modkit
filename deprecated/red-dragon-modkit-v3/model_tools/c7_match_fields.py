"""Brute-force the per-match field layout: among the bits affecting a match, find a split that
explains (offset, length) for as many matches as possible.
"""
import pickle
import re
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
    mts = p[d1 * 4:]

    def cbit(i):
        return (ctrl[i // 8] >> (i % 8)) & 1

    def mbit(i):
        return (mts[i // 8] >> (i % 8)) & 1

    dec = lzplus.LzPlus()
    out = list(struct.unpack("<%dH" % count, dec.decode(p, count, 2)))

    ctrl_first = {}
    for ln in open(ROOT + r"\exported\c7_bits.txt", encoding="utf-8").read().splitlines()[2:]:
        m = re.match(r"\s*(\d+)\s+(-?\d+)\s+(-?\d+)", ln)
        if m:
            b, _ch, f = (int(x) for x in m.groups())
            ctrl_first[b] = f
    mb = {}
    for ln in open(ROOT + r"\exported\c7_match_bits.txt", encoding="utf-8"):
        a = ln.split()
        if len(a) == 3:
            b, n, f = (int(x) for x in a)
            mb[b] = (n, f)

    starts = []
    prev = 10
    for k in range(994):
        s = ctrl_first.get(10 + k)
        if s is None or s <= prev:
            s = prev
        starts.append(s)
        prev = s + 1
    toks = []
    for k in range(994):
        s = starts[k]
        e = starts[k + 1] if k + 1 < 994 else count
        toks.append((s, max(1, e - s), cbit(10 + k)))

    by_first = {}
    for b, (n, f) in mb.items():
        if f >= 0:
            by_first.setdefault(f, []).append(b)

    matches = []
    for s, L, typ in toks:
        if typ != 1:
            continue
        seg = out[s:s + L]
        offs = sorted(s - q for q in range(0, s - L + 1) if out[q:q + L] == seg)
        bits = sorted(by_first.get(s, []))
        matches.append({"s": s, "L": L, "offs": offs, "bits": bits})
    print("matches:", len(matches))

    # try layouts: bits in address order split into (off, len) or (len, off); both "+1" semantics
    best = []
    for order in ("off_first", "len_first"):
        for add in (0, 1):
            ok = 0
            tested = 0
            fails = []
            for m in matches:
                bits = m["bits"]
                if not bits or m["L"] < 1:
                    continue
                nb = len(bits)
                found = False
                for w in range(1, nb):
                    if order == "off_first":
                        ob, lb = bits[:w], bits[w:]
                    else:
                        lb, ob = bits[:w], bits[w:]
                    ov = sum(mbit(b) << j for j, b in enumerate(ob)) + add
                    lv = sum(mbit(b) << j for j, b in enumerate(lb)) + add
                    if (ov in [o for o in m["offs"]]) and lv == m["L"]:
                        found = True
                        break
                    if (ov in m["offs"]) and (lv + 1 == m["L"] or lv == m["L"] - 1):
                        found = True
                        break
                tested += 1
                if found:
                    ok += 1
                elif len(fails) < 6:
                    fails.append((m["s"], m["L"], m["offs"][:2], bits, "".join(str(mbit(b)) for b in bits)))
            print("%-9s add=%d : %d/%d" % (order, add, ok, tested))
            for f in fails[:4]:
                print("   fail s=%d L=%d offs=%s bits=%s vals=%s" % f)
    return 0


if __name__ == "__main__":
    sys.exit(main())
