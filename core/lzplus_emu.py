"""Emulate WarGame3.exe's own TLZPlusEntropyCodec with Unicorn.

The engine image is mapped at its fixed base 0x400000 and the codec entry
`0x5E5B40` is called as a plain C function:

    0x5E5B40(&dst, &src)     // __cdecl, picks <N,ushort> from src[2] & 0x3f

`src` points at the SUBP payload ("01 14 N 00 count A B d0 d1 ..."), `dst`
receives `count` uint16 symbols.  Constant tables and CRT helpers live inside
the mapped image; only real Win32 imports (memcpy & co, reached through the
IAT thunks at 0x1816000+) are emulated in Python.

    python core\\lzplus_emu.py            # pilote regression test
    python core\\lzplus_emu.py --all      # decode every SUBP block
"""
import os
import collections
import struct
import sys
import time

import pefile
from unicorn import (Uc, UC_ARCH_X86, UC_HOOK_CODE, UC_HOOK_MEM_UNMAPPED,
                     UC_MODE_32, UC_PROT_ALL, UcError)
from unicorn.x86_const import (UC_X86_REG_EAX, UC_X86_REG_EBP,
                               UC_X86_REG_EFLAGS, UC_X86_REG_EIP,
                               UC_X86_REG_ESP)

EXE = r"D:\Program Files\Epic Games\WargameRedDragon\WarGame3.exe"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SPK = ROOT + r"\extract\mesh_all.spk"

IMAGE_BASE = 0x400000
CODEC_ENTRY = 0x5E5B40

PAYLOAD = 0x30000000
DST = 0x32000000
STACK = 0x34000000
STACK_TOP = STACK + 0x00080000
DST_SLOT = 0x39000000
SRC_SLOT = 0x37000000
RET = 0x38000000

THUNK_LO = 0x1816000
THUNK_HI = 0x1816400


def _read_cstr(mu, va, limit=64):
    out = bytearray()
    for i in range(limit):
        c = mu.mem_read(va + i, 1)[0]
        if not c:
            break
        out.append(c)
    return bytes(out).decode("latin-1", "replace")


class Codec(object):
    def __init__(self, entry=CODEC_ENTRY, trace=False, quiet=False):
        pe = pefile.PE(EXE)
        self.pe = pe
        self.image = pe.get_memory_mapped_image()
        self.size = (len(self.image) + 0xFFF) & ~0xFFF
        self.entry = entry
        self.trace = trace
        self.unknown_imports = []
        self.imports = {}
        for mod in getattr(pe, "DIRECTORY_ENTRY_IMPORT", []):
            for imp in mod.imports:
                self.imports[imp.address] = imp.name.decode() if imp.name else "#%d" % imp.ordinal
        # the compiler routes calls through `jmp dword ptr [IAT]` thunks; map
        # each thunk address to the import name too
        self.thunks = {}
        blob = self.image
        for va in range(THUNK_LO, THUNK_HI - 6):
            off = va - IMAGE_BASE
            if blob[off] == 0xFF and blob[off + 1] == 0x25:
                iat = struct.unpack_from("<I", blob, off + 2)[0]
                if iat in self.imports:
                    self.thunks[va] = self.imports[iat]
        if not quiet:
            print("thunks:", ", ".join("%08X=%s" % (k, v) for k, v in sorted(self.thunks.items())))
        self.ring = collections.deque(maxlen=64)
        self.ninsn = 0
        self._setup()

    # ------------------------------------------------------------------ setup
    def _apply_static_tables(self):
        """Fill the codec's constant tables.

        Several lookup tables live in the uninitialised tail of .data and are
        copied there at start-up by tiny initialisers of the form

            movaps xmm0, [<rdata source>] ; movaps [<data table>], xmm0 ; ret

        Running the decoder without them makes the 13-bit (UV) unpacker mask
        everything to zero, so replay those copies here.
        """
        img = self.image
        base = IMAGE_BASE
        filled = 0
        for i in range(len(img) - 14):
            # 0F 28 05 <src32>   movaps xmm0, [src]
            if img[i] != 0x0F or img[i + 1] != 0x28 or img[i + 2] != 0x05:
                continue
            # 0F 29 05 <dst32>   movaps [dst], xmm0
            j = i + 7
            if j + 7 > len(img):
                continue
            if img[j] != 0x0F or img[j + 1] != 0x29 or img[j + 2] != 0x05:
                continue
            src = struct.unpack_from("<I", img, i + 3)[0]
            dst = struct.unpack_from("<I", img, j + 3)[0]
            if not (base <= src < base + len(img)) or not (base <= dst < base + len(img)):
                continue
            if img[j + 7:j + 8] != b"\xc3":        # only the trivial form
                continue
            self.mu.mem_write(dst, bytes(self.mu.mem_read(src, 16)))
            filled += 1
        self.tables_filled = filled

    def _setup(self):
        mu = Uc(UC_ARCH_X86, UC_MODE_32)
        self.mu = mu
        mu.mem_map(IMAGE_BASE, self.size, UC_PROT_ALL)
        mu.mem_write(IMAGE_BASE, self.image)
        # unicorn 2.1.4 cannot set a 32-bit FS base (reg id 250 is a no-op), so
        # the engine's fs:[0] SEH accesses simply land on address 0.
        mu.mem_map(0, 0x1000, UC_PROT_ALL)
        mu.mem_write(0, struct.pack("<I", 0xFFFFFFFF))
        for base, size in ((PAYLOAD, 0x1000000), (DST, 0x2000000),
                           (STACK, 0x100000), (SRC_SLOT, 0x1000),
                           (DST_SLOT, 0x1000), (RET, 0x1000)):
            mu.mem_map(base, size, UC_PROT_ALL)
        mu.hook_add(UC_HOOK_MEM_UNMAPPED, self._on_unmapped)
        mu.hook_add(UC_HOOK_CODE, self._on_code, begin=THUNK_LO, end=THUNK_HI)
        if self.trace:
            mu.hook_add(UC_HOOK_CODE, self._ring)
        self._apply_static_tables()

    def _ring(self, uc, address, size, user):
        self.ring.append(address)

    def _on_unmapped(self, uc, access, address, size, value, user):
        eip = uc.reg_read(UC_X86_REG_EIP)
        esp = uc.reg_read(UC_X86_REG_ESP)
        if self.trace:
            print("  last insns: %s" % " ".join("%08X" % a for a in self.ring))
        raise RuntimeError("unmapped %s @%08X size=%d from eip=%08X esp=%08X"
                           % ("rd" if access == 16 else "wr", address, size, eip, esp))

    # ---------------------------------------------------------------- imports
    def _on_code(self, uc, address, size, user):
        name = self.thunks.get(address)
        if name is None:
            raise RuntimeError("call into non-import thunk %08X" % address)
        esp = uc.reg_read(UC_X86_REG_ESP)
        ret = struct.unpack("<I", uc.mem_read(esp, 4))[0]
        a = [struct.unpack("<I", uc.mem_read(esp + 4 + 4 * i, 4))[0] for i in range(4)]
        if name in ("memcpy", "memmove", "RtlCopyMemory"):
            n = a[2]
            if n:
                buf = bytes(uc.mem_read(a[1], n))
                uc.mem_write(a[0], buf)
            rv = a[0]
        elif name in ("memset",):
            n = a[2]
            if n:
                uc.mem_write(a[0], bytes([a[1] & 0xFF]) * n)
            rv = a[0]
        elif name in ("memcmp",):
            x = bytes(uc.mem_read(a[0], a[2]))
            y = bytes(uc.mem_read(a[1], a[2]))
            rv = 0 if x == y else (1 if x > y else -1) & 0xFFFFFFFF
        elif name in ("strlen",):
            rv = len(_read_cstr(uc, a[0], 4096))
        else:
            if name not in self.unknown_imports:
                self.unknown_imports.append(name)
                print("  !! unimplemented import %s" % name)
            raise RuntimeError("unimplemented import %s" % name)
        uc.reg_write(UC_X86_REG_EAX, rv & 0xFFFFFFFF)
        uc.reg_write(UC_X86_REG_ESP, esp + 4)
        uc.reg_write(UC_X86_REG_EIP, ret)

    # ------------------------------------------------------------------- call
    def decode(self, payload, count, timeout_us=120 * 1000 * 1000, src_size=None):
        mu = self.mu
        mu.mem_write(PAYLOAD, bytes(payload))
        if src_size is None:
            src_size = len(payload)
        mu.mem_write(SRC_SLOT, struct.pack("<II", PAYLOAD, src_size))
        mu.mem_write(DST_SLOT, struct.pack("<I", DST))
        mu.mem_write(DST, b"\0" * (count * 2 + 64))
        sp = STACK_TOP
        for v in (0, SRC_SLOT, DST_SLOT, RET):
            sp -= 4
            mu.mem_write(sp, struct.pack("<I", v))
        mu.reg_write(UC_X86_REG_ESP, sp)
        mu.reg_write(UC_X86_REG_EBP, 0)
        mu.reg_write(UC_X86_REG_EFLAGS, 0x202)
        t0 = time.time()
        try:
            mu.emu_start(self.entry, RET, timeout=timeout_us)
        except UcError as e:
            raise RuntimeError("uc error %s at eip=%08X esp=%08X" % (
                e, mu.reg_read(UC_X86_REG_EIP), mu.reg_read(UC_X86_REG_ESP)))
        return bytes(mu.mem_read(DST, count * 2)), time.time() - t0


# --------------------------------------------------------------- spk payload
def subp_payloads(spk_path=SPK, limit=None):
    """Yield (vbuf_offset, subp_index, payload, count) for every SUBP block."""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import spkmesh
    s = spkmesh.Spk(spk_path)
    seen = set()
    out = []
    for boff, bsize, bcount, btype in s.vbufs:
        if boff in seen:
            continue
        seen.add(boff)
        blk = s.vstream[boff:boff + bsize]
        # inline stream at +16 (uchar N=8) then the SUBP blocks at X+16
        x = struct.unpack_from("<I", blk, 12)[0]
        pos = x + 16
        idx = 0
        while pos + 20 <= len(blk) and blk[pos:pos + 4] == b"SUBP":
            ps = struct.unpack_from("<I", blk, pos + 16)[0]
            payload = blk[pos + 20:pos + 20 + ps]
            if len(payload) < 20:
                break
            tag, cnt = struct.unpack_from("<II", payload, 0)
            out.append((boff, idx, payload, cnt, tag))
            idx += 1
            pos += 20 + ps
        if limit and len(out) > limit:
            break
    return out


def pilote_payload():
    for boff, idx, payload, cnt, tag in subp_payloads():
        if boff == 90937448:
            return payload, cnt, tag
    raise SystemExit("pilote vbuf not found")


def main():
    if "--all" in sys.argv:
        return batch()
    payload, count, tag = pilote_payload()
    print("payload %d bytes  tag=0x%08X  count=%d" % (len(payload), tag, count))
    c = Codec(trace="-v" in sys.argv)
    out, dt = c.decode(payload, count)
    print("decoded %d bytes in %.2fs" % (len(out), dt))
    print("head:", out[:32].hex())
    gt = open(ROOT + r"\capture\run10_armory_20261110\subp_00003.bin", "rb").read()
    print("truth %d bytes -> %s" % (len(gt), "MATCH" if out == gt else "MISMATCH"))
    if out != gt:
        for i in range(min(len(out), len(gt))):
            if out[i] != gt[i]:
                print("first diff at %d: got %02X want %02X" % (i, out[i], gt[i]))
                break


def batch():
    raise SystemExit("batch not wired yet")


if __name__ == "__main__":
    main()
