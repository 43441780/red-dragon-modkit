"""LZ+ encoder (u16 family) - reverse-engineered from 0x5EBEB0.

Writes payloads in the format documented in c7_decode.py:
  header 20B | token bits (LSB-first 32-bit LE words) | literal u16 pool | match records

Match records (byte cursor, little-endian u32 read, low bits first):
  short 9bit-offset?  (b&3)!=3:
      len = (b&3)+1 (1..3)
      b&4 -> offset=(b>>3)&0x1F +1, advance 1
      else -> offset=(b>>3)&0x1FFF +1, advance 2
  long (b&3)==3:
      b&4 -> offset=(b>>11)&0x1FFF +1, len=((b>>3)&0xFF)+4, advance 3
      else -> offset=(b>>7)&0x1FF +1,  len=((b>>3)&0xF)+4,  advance 2

    python tools\\c7_encode.py selftest    # encode corpus u16 streams, decode both ways
"""
import pickle
import struct
import sys

ROOT = r"D:\DeepSeek Harnees\WarGame Red Dragon"
sys.path.insert(0, ROOT + r"\tools")
import bisect

import c7_decode
import lzplus

_bisect_left = bisect.bisect_left


def match_record(offset, length):
    """Return encoded match record bytes for (offset>=1, length)."""
    if length <= 3:
        b = (length - 1)  # low 2 bits
        if offset <= 0x20:
            b |= 4                       # 5-bit offset variant, advance 1
            b |= ((offset - 1) & 0x1F) << 3
            return struct.pack("<I", b)[:1]
        if offset <= 0x2000:
            b &= ~4
            b |= ((offset - 1) & 0x1FFF) << 3
            return struct.pack("<I", b)[:2]
        raise ValueError("offset too big for short match: %d" % offset)
    if length <= 19 and offset <= 0x200:
        b = 3 | (((length - 4) & 0xF) << 3) | (((offset - 1) & 0x1FF) << 7)
        return struct.pack("<I", b)[:2]
    if length <= 258 and offset <= 0x2000:
        b = 3 | 4 | (((length - 4) & 0xFF) << 3) | (((offset - 1) & 0x1FFF) << 11)
        return struct.pack("<I", b)[:3]
    raise ValueError("match too big: len=%d off=%d" % (length, offset))


def _match_cost(offset, length):
    if length <= 3:
        return 1 if offset <= 32 else 2
    if length <= 19 and offset <= 512:
        return 2
    return 3


WIN = 32          # candidate window per position (speed/quality tradeoff)


def tokenize(vals, elem=2):
    """DP (shortest path) LZ77 parse over bounded hash-chain candidates."""
    n = len(vals)
    lit_cost = 2 if elem == 2 else 1
    lit = lit_cost + 0.125
    bit = 0.125

    chains = {}
    keys = [None] * n
    for i in range(n - 2):
        key = (vals[i], vals[i + 1], vals[i + 2])
        keys[i] = key
        chains.setdefault(key, []).append(i)
    pairs = {}
    for i in range(n - 1):
        pairs.setdefault((vals[i], vals[i + 1]), []).append(i)

    cost = [0.0] * (n + 1)
    choice = [None] * n
    for i in range(n - 1, -1, -1):
        best = lit + cost[i + 1]
        ch = ("lit",)
        maxL = min(258, n - i)
        cand = []
        chain = chains.get(keys[i], []) if keys[i] is not None else []
        k = _bisect_left(chain, i)
        for j in reversed(chain[max(0, k - WIN):k]):
            if i - j > 8192:
                break
            L = 0
            while L < maxL and vals[j + L] == vals[i + L]:
                L += 1
            if L >= 1:
                cand.append((L, i - j))
            if L >= 64:
                break
        if maxL >= 1:
            lst = pairs.get((vals[i], vals[i + 1]), []) if i + 1 < n else []
            k2 = _bisect_left(lst, i)
            for j in reversed(lst[max(0, k2 - 64):k2]):
                if i - j > 8192:
                    break
                L = 0
                while L < maxL and vals[j + L] == vals[i + L]:
                    L += 1
                if L >= 1:
                    cand.append((L, i - j))
        seen_len = set()
        for L, off in cand:
            if L in seen_len:
                continue
            seen_len.add(L)
            v = _match_cost(off, L) + bit + cost[i + L]
            if v < best:
                best = v
                ch = ("match", L, off)
        cost[i] = best
        choice[i] = ch

    tokens = []
    literals = []
    matches = bytearray()
    i = 0
    while i < n:
        ch = choice[i]
        if ch[0] == "match":
            tokens.append(("match", None))
            matches += match_record(ch[2], ch[1])
            i += ch[1]
        else:
            tokens.append(("lit", vals[i]))
            literals.append(vals[i])
            i += 1
    return tokens, literals, bytes(matches)


def encode(vals, elem=2, lanes=None):
    if lanes is None:
        lanes = 16 if elem == 2 else 8
    tokens, literals, matches = tokenize(vals)
    ntok = len(tokens)
    nlit = len(literals)

    # token bits, LSB-first into 32-bit words
    words = []
    w = 0
    nb = 0
    for kind, _ in tokens:
        if kind == "match":
            w |= 1 << nb
        nb += 1
        if nb == 32:
            words.append(w)
            w = 0
            nb = 0
    if nb:
        words.append(w)
    tok_bytes = b"".join(struct.pack("<I", x) for x in words)

    k = 4
    lit_start = 20 + len(tok_bytes)
    lit_start = (lit_start + 3) & ~3
    d0 = lit_start // k
    if elem == 2:
        lit_bytes = b"".join(struct.pack("<H", v) for v in literals)
    else:
        lit_bytes = bytes(v & 0xFF for v in literals)
    lit_bytes += b"\0" * ((4 - len(lit_bytes) % 4) % 4)
    match_start = lit_start + len(lit_bytes)
    match_start = (match_start + 3) & ~3
    d1 = match_start // k

    payload = bytearray()
    tag = (0x00101401 if elem == 2 else 0x00081401) | ((lanes & 0x3F) << 16)
    payload += struct.pack("<I", tag)
    payload[2] = (lanes & 0x3F)  # keep raw bit clear
    payload[3] = 0               # k = 4
    payload += struct.pack("<III", len(vals), nlit, len(matches))
    payload += struct.pack("<HH", d0, d1)
    assert len(payload) == 20
    payload += tok_bytes
    payload += b"\0" * (lit_start - len(payload))
    payload += lit_bytes
    payload += b"\0" * (match_start - len(payload))
    payload += matches
    return bytes(payload), {"tokens": ntok, "literals": nlit, "match_bytes": len(matches)}


def selftest():
    corpus = pickle.load(open(ROOT + r"\exported\c7_corpus.pkl", "rb"))
    dec = lzplus.LzPlus()
    ok = bad = 0
    for r in corpus:
        if r["elem"] != 2:
            continue
        ref = list(struct.unpack("<%dH" % r["count"], dec.decode(r["payload"], r["count"], 2)))
        try:
            p, stats = encode(ref)
            mine = c7_decode.decode(p, 2)
            eng = list(struct.unpack("<%dH" % len(ref), dec.decode(p, len(ref), 2)))
        except Exception as e:
            bad += 1
            print("fail mesh=%s comp=%s EXC %s" % (r["mesh"], r["comp"], e))
            continue
        if mine == ref and eng == ref:
            ok += 1
            if ok <= 3:
                print("ok mesh=%s orig=%dB new=%dB %s" % (r["mesh"], len(r["payload"]), len(p), stats))
        else:
            bad += 1
            print("fail mesh=%s comp=%s mine_ok=%s eng_ok=%s" %
                  (r["mesh"], r["comp"], mine == ref, eng == ref))
    print("encoder selftest: ok=%d bad=%d" % (ok, bad))


def selftest_u8():
    corpus = pickle.load(open(ROOT + r"\exported\c7_corpus.pkl", "rb"))
    dec = lzplus.LzPlus()
    ok = bad = 0
    sizes = []
    for r in corpus:
        if r["elem"] != 1:
            continue
        ref = list(dec.decode(r["payload"], r["count"], 1))
        try:
            p, stats = encode(ref, elem=1)
            mine = c7_decode.decode(p, 1)
            eng = list(dec.decode(p, len(ref), 1))
        except Exception as e:
            bad += 1
            print("u8 fail mesh=%s EXC %s" % (r["mesh"], e))
            continue
        if mine == ref and eng == ref:
            ok += 1
            sizes.append((len(r["payload"]), len(p)))
        else:
            bad += 1
            print("u8 fail mesh=%s mine_ok=%s eng_ok=%s" % (r["mesh"], mine == ref, eng == ref))
    print("u8 encoder selftest: ok=%d bad=%d" % (ok, bad))
    if sizes:
        import statistics
        ratio = statistics.median([b / a for a, b in sizes])
        print("u8 size ratio median: %.3f" % ratio)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "u8":
        selftest_u8()
    else:
        selftest()
