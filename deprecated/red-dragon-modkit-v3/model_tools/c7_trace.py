"""Instrument the engine decoder: dump register state when the match branch is entered.

Hook at 0x5EDD05 (match token branch) and 0x5EDDA0 (long-match escape), logging
edx/eax/esi/[ebp-0xbc]/[ebp-0xb0] so we can correlate them with the known
(offset, length) of each match.
"""
import struct
import sys

from unicorn import UC_HOOK_CODE
from unicorn.x86_const import (UC_X86_REG_EAX, UC_X86_REG_EBP, UC_X86_REG_EDI,
                               UC_X86_REG_EDX, UC_X86_REG_ESI)

ROOT = r"D:\DeepSeek Harnees\WarGame Red Dragon"
sys.path.insert(0, ROOT + r"\tools")
import lzplus
import lzplus_emu
import spkmesh

ADDR_MATCH = 0x5EDD05
ADDR_LONG = 0x5EDDA0


def get_payload():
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
            _b, subps = lzplus.split_vbuf_full(blob)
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
    return cands[0] if cands else None


def main():
    cnt2, plen, payload = get_payload()
    tag, count, A, B, d0, d1 = struct.unpack_from("<IIIIHH", payload, 0)
    print("payload count=%d len=%d A=%d B=%d d0=%d d1=%d" % (count, plen, A, B, d0, d1))
    dec = lzplus.LzPlus()
    out = struct.unpack("<%dH" % count, dec.decode(payload, count, 2))
    print("output:", out)

    codec = lzplus_emu.Codec(quiet=True)
    events = []

    def on_code(uc, address, size, user):
        ebp = uc.reg_read(UC_X86_REG_EBP)
        def u32(off):
            return struct.unpack("<I", uc.mem_read(ebp + off, 4))[0]
        events.append({
            "pc": address,
            "eax": uc.reg_read(UC_X86_REG_EAX),
            "edx": uc.reg_read(UC_X86_REG_EDX),
            "esi": uc.reg_read(UC_X86_REG_ESI),
            "edi": uc.reg_read(UC_X86_REG_EDI),
            "m_b0": u32(-0xb0),
            "m_a4": u32(-0xa4),
            "m_a8": u32(-0xa8),
            "m_ac": u32(-0xac),
            "m_bc": u32(-0xbc),
        })

    import collections
    seq = []
    freq = collections.Counter()
    hit = {0x5EDD05: 0, 0x5EDDA0: 0}
    def on_any(uc, address, size, user):
        freq[address] += 1
        if address in hit:
            hit[address] += 1
        if len(seq) < 400:
            seq.append((address, uc.reg_read(UC_X86_REG_EDX), uc.reg_read(UC_X86_REG_EAX)))
    codec.mu.hook_add(UC_HOOK_CODE, on_any, begin=lzplus_emu.IMAGE_BASE,
                      end=lzplus_emu.IMAGE_BASE + codec.size)
    out2, dt = codec.decode(payload, count)
    print("events:", len(events))
    print("match-branch hits:", {hex(k): v for k, v in hit.items()})
    print("top pcs:", [(hex(a), n) for a, n in freq.most_common(24)])
    print("any 0x5EDxxx:", [hex(a) for a in freq if 0x5ED000 <= a < 0x5EE000][:20])
    for i, e in enumerate(events[:40]):
        print("  ev%-2d pc=0x%X eax=0x%X edx=0x%X esi=%d edi=0x%X ebc=0x%X b0=0x%X ac=0x%X a8=0x%X"
              % (i, e["pc"], e["eax"], e["edx"], e["esi"], e["edi"], e["m_bc"], e["m_b0"],
                 e["m_ac"], e["m_a8"]))


if __name__ == "__main__":
    main()
