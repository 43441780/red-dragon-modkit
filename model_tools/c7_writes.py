"""Log which engine instruction writes each output symbol (DST) - reveals literal vs match code.

    python tools\\c7_writes.py [big|small]
"""
import struct
import sys

from unicorn import UC_HOOK_MEM_WRITE
from unicorn.x86_const import (UC_X86_REG_EAX, UC_X86_REG_EBP, UC_X86_REG_EDI,
                               UC_X86_REG_EDX, UC_X86_REG_ESI, UC_X86_REG_EIP)

ROOT = r"D:\DeepSeek Harnees\WarGame Red Dragon"
sys.path.insert(0, ROOT + r"\tools")
import lzplus
import lzplus_emu

CORPUS = ROOT + r"\exported\c7_corpus.pkl"


def pick_big():
    import pickle
    corpus = pickle.load(open(CORPUS, "rb"))
    for r in corpus:
        p = r["payload"]
        tag, count, A, B, d0, d1 = struct.unpack_from("<IIIIHH", p, 0)
        if r["elem"] == 2 and 2000 < count < 8000 and A > 50 and B > 20:
            return bytes(p), count
    raise SystemExit("no big sample")


def pick_small():
    import spkmesh
    import lzplus as L
    s = spkmesh.Spk(data=open(ROOT + r"\exported\_base_mesh.spk", "rb").read())
    cands = []
    for m in s.meshes:
        try:
            recs = s.subparts(m)
        except Exception:
            continue
        if not recs:
            continue
        try:
            off, size, cnt, typ = s.vbufs[recs[0][3]]
        except Exception:
            continue
        blob = s.vstream[off:off + size]
        if not blob.startswith(b"VBUF"):
            continue
        try:
            _b, subps = L.split_vbuf_full(blob)
        except Exception:
            continue
        for comp, flags, payload in subps:
            tag = int.from_bytes(payload[0:4], "little")
            cnt2 = int.from_bytes(payload[4:8], "little")
            if tag & 0x800000:
                continue
            if comp == 2 and 40 <= cnt2 <= 120 and len(payload) < 200:
                cands.append((cnt2, len(payload), bytes(payload)))
    cands.sort()
    return cands[0][2], cands[0][0]


def main():
    which = sys.argv[1] if len(sys.argv) > 1 else "small"
    payload, count = (pick_big() if which == "big" else pick_small())
    tag, _c, A, B, d0, d1 = struct.unpack_from("<IIIIHH", payload, 0)
    print("%s payload: count=%d len=%d A=%d B=%d d0=%d d1=%d"
          % (which, count, len(payload), A, B, d0, d1))
    codec = lzplus_emu.Codec(quiet=True)
    dst_lo, dst_hi = lzplus_emu.DST, lzplus_emu.DST + count * 2
    writes = []

    def on_write(uc, access, address, size, value, user):
        if dst_lo <= address < dst_hi:
            ebp = uc.reg_read(UC_X86_REG_EBP)
            writes.append({
                "pc": uc.reg_read(UC_X86_REG_EIP),
                "addr": address,
                "size": size,
                "val": value,
                "eax": uc.reg_read(UC_X86_REG_EAX),
                "edi": uc.reg_read(UC_X86_REG_EDI),
                "esi": uc.reg_read(UC_X86_REG_ESI),
                "ebp": ebp,
            })

    codec.mu.hook_add(UC_HOOK_MEM_WRITE, on_write)
    out, dt = codec.decode(payload, count)
    syms = struct.unpack("<%dH" % count, out)
    print("writes:", len(writes), "time %.3fs" % dt)
    # group by symbol index
    bysym = {}
    for w in writes:
        idx = (w["addr"] - dst_lo) // 2
        bysym.setdefault(idx, []).append(w)
    # compress: sequence of (sym index, pc, size) for first 60 symbols
    print("\nfirst 60 symbols: index -> write pcs")
    for i in range(min(60, count)):
        ws = bysym.get(i, [])
        print("  [%2d] val=0x%04X  %s" % (i, syms[i], [(hex(w["pc"]), w["size"]) for w in ws]))


if __name__ == "__main__":
    main()
