"""Pure-Python LZ+ decoder for the SUBP payloads (reverse-engineered from the engine code).

Payload layout (confirmed from 0x5EBEB0 disassembly):
  +0  u32 tag
  +2  byte: low6 = N lanes, bit7 = raw
  +3  byte: shift marker -> unit k = 1 << (payload[3] + 2) (0 -> 4 bytes)
  +4  u32 count                      # output symbols
  +8  u32 A
  +12 u32 B
  +16 u16 d0 -> token stream size  = d0 * k, stream at [20, 20+d0*k)
  +18 u16 d1 -> match region start = d1 * k (absolute offset from payload start)
  tokens   : bit packed LSB-first in 32-bit LE words; 0=literal, 1=match
  literals : u16 values, consumed sequentially
  matches  : byte-aligned records, cursor advanced 1/2/3 bytes per match:
      b = u32 LE at cursor
      if (b & 3) != 3:                       # short match
          length = (b & 3) + 1               # 1..3
          if b & 4: offset = (b >> 3) & 0x1F ; adv = 1
          else:     offset = (b >> 3) & 0x1FFF; adv = 2
      else:                                  # long match
          if b & 4: offset = (b >> 11) & 0x1FFF; lcode = (b >> 3) & 0xFF; adv = 3
          else:     offset = (b >> 7) & 0x1FF ; lcode = (b >> 3) & 0xF ; adv = 2
          length = lcode + 4
      offset += 1

    python tools\\c7_decode.py selftest   # compare with the unicorn engine decoder
"""
import pickle
import struct
import sys

ROOT = r"D:\DeepSeek Harnees\WarGame Red Dragon"
sys.path.insert(0, ROOT + r"\tools")
import lzplus


class Corrupt(Exception):
    pass


def parse_header(p):
    tag, count, A, B, d0, d1 = struct.unpack_from("<IIIIHH", p, 0)
    nflag = p[2]
    lanes = nflag & 0x3F
    raw = bool(nflag & 0x80)
    k = 1 << ((p[3] & 0xFF) + 2)
    return {
        "tag": tag, "count": count, "A": A, "B": B, "d0": d0, "d1": d1,
        "lanes": lanes, "raw": raw, "k": k, "lit_bits": (lanes & 0x3F) or 8,
        "tok_lo": 20, "tok_hi": d0 * k,
        "lit_lo": d0 * k, "lit_hi": d1 * k,
        "match_lo": d1 * k, "match_hi": len(p),
    }


def decode(payload, elem=2):
    h = parse_header(payload)
    if h["raw"]:
        n = h["count"]
        start = 8
        if elem == 2:
            return list(struct.unpack_from("<%dH" % n, payload, start))
        return list(payload[start:start + n])

    count = h["count"]
    tok = payload[h["tok_lo"]:h["tok_hi"]]
    lit = payload[h["lit_lo"]:h["lit_hi"]]
    match = payload[h["match_lo"]:h["match_hi"]]

    toks = struct.unpack_from("<%dI" % (len(tok) // 4), tok, 0) if len(tok) >= 4 else ()
    bits = []
    for w in toks:
        for i in range(32):
            bits.append((w >> i) & 1)
    bpos = 0
    total_bits = len(bits)
    lit_bits = h["lit_bits"]
    lit_bits_list = []
    for byte in lit:
        for i in range(8):
            lit_bits_list.append((byte >> i) & 1)
    lpos = 0
    lit_idx = 0
    mcur = 0
    out = []
    while len(out) < count:
        if bpos >= total_bits:
            raise Corrupt("token stream exhausted at %d/%d" % (len(out), count))
        bit = bits[bpos]
        bpos += 1
        if bit == 0:
            if lpos + lit_bits > len(lit_bits_list):
                raise Corrupt("literal pool exhausted at %d" % lit_idx)
            v = 0
            for kbit in range(lit_bits):
                v |= lit_bits_list[lpos] << kbit
                lpos += 1
            out.append(v)
            lit_idx += 1
            continue
        chunk = match[mcur:mcur + 4]
        if len(chunk) < 4:
            chunk = chunk + b"\0" * (4 - len(chunk))
        b = struct.unpack_from("<I", chunk, 0)[0]
        if (b & 3) != 3:
            length = (b & 3) + 1
            if b & 4:
                offset = ((b >> 3) & 0x1F) + 1
                mcur += 1
            else:
                offset = ((b >> 3) & 0x1FFF) + 1
                mcur += 2
        else:
            if b & 4:
                offset = ((b >> 11) & 0x1FFF) + 1
                length = ((b >> 3) & 0xFF) + 4
                mcur += 3
            else:
                offset = ((b >> 7) & 0x1FF) + 1
                length = ((b >> 3) & 0xF) + 4
                mcur += 2
        src = len(out) - offset
        if src < 0:
            raise Corrupt("offset %d beyond output start %d" % (offset, src))
        for k in range(length):
            out.append(out[src + k])
        if len(out) > count:
            del out[count:]
    return out


def main():
    corpus = pickle.load(open(ROOT + r"\exported\c7_corpus.pkl", "rb"))
    ok = bad = 0
    fails = []
    for r in corpus:
        if r["elem"] != 2:
            continue
        elem = r["elem"]
        try:
            mine = decode(r["payload"], elem)
        except Exception as e:
            bad += 1
            fails.append((r["mesh"], r["comp"], "EXC %s" % e))
            continue
        dec = lzplus.LzPlus()
        ref = list(struct.unpack("<%dH" % r["count"], dec.decode(r["payload"], r["count"], elem)))
        if mine == ref:
            ok += 1
        else:
            bad += 1
            first = next((i for i, (a, b) in enumerate(zip(mine, ref)) if a != b), None)
            fails.append((r["mesh"], r["comp"], "diff at %s (%s vs %s)" % (
                first, mine[first] if first is not None else None,
                ref[first] if first is not None else None)))
    print("u16 corpus: ok=%d bad=%d" % (ok, bad))
    for f in fails[:12]:
        print("  fail:", f)


if __name__ == "__main__":
    main()
