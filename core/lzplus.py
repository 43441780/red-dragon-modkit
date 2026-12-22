"""Offline TLZPlus decompressor — runs the engine's own codec under Unicorn.

`WarGame3.exe` keeps its image at a fixed base (0x400000, no relocations), so
the two static codec front-ends can be called as plain C functions:

    0x5E5B40(&dst, &src)   -> TLZPlusEntropyCodec<N, uint16>   (count u16 out)
    0x5E5A70(&dst, &src)   -> TLZPlusEntropyCodec<N, uint8>    (count u8 out)

`src` points at a {payload_ptr, payload_len} struct, `dst` at a {out_ptr}
struct; both functions pick N = payload[2] & 0x3f themselves.  Everything else
(constant tables, memcpy, SEH, security cookie) runs inside the emulated image,
which is why the output is bit-exact with the game.

Usage:
    import lzplus
    d = lzplus.LzPlus()
    data = d.decode(payload, count, 2)      # 2 = element size
"""
import os
import struct
import sys
import threading

import lzplus_emu as _emu

_U16_ENTRY = 0x5E5B40
_U8_ENTRY = 0x5E5A70


_SHARED = None


def shared():
    """Reuse one emulated codec across a process (setup is expensive)."""
    global _SHARED
    if _SHARED is None:
        _SHARED = LzPlus()
    return _SHARED


class LzPlus(object):
    """One emulated engine per element family (keeps the per-call overhead low)."""

    def __init__(self, verbose=False):
        self.verbose = verbose
        self._lock = threading.Lock()
        self._u16 = None
        self._u8 = None

    def _codec(self, elem):
        if elem == 2:
            if self._u16 is None:
                self._u16 = _emu.Codec(entry=_U16_ENTRY, quiet=not self.verbose)
            return self._u16
        if self._u8 is None:
            self._u8 = _emu.Codec(entry=_U8_ENTRY, quiet=not self.verbose)
        return self._u8

    def decode(self, payload, count, elem=2):
        """Return `count` elements (elem = 1 or 2 bytes) of decompressed data."""
        if count == 0:
            return b""
        with self._lock:
            codec = self._codec(elem)
            out, _dt = codec.decode(payload, count, src_size=len(payload))
        return out[:count * elem]


# --------------------------------------------------------------------- VBUF
def split_vbuf_full(blk):
    """Split one VBUF blob into (base_payload, [(comp, flags, payload), ...]).

    `comp` is the component id from the SUBP header (2 = 3x u16, 4 = 4x u8,
    6 = 2x u16) and `flags` packs the byte offset inside the vertex (high byte)
    plus bit 1 = "delta coded with the base table".
    """
    inline_len = struct.unpack_from("<I", blk, 12)[0]
    base_payload = blk[16:16 + inline_len]
    subps = []
    pos = 16 + inline_len
    if blk[pos:pos + 4] != b"SUBP":        # 1..3 bytes of alignment padding
        hit = blk.find(b"SUBP", pos, pos + 16)
        if hit >= 0:
            pos = hit
    while pos + 20 <= len(blk) and blk[pos:pos + 4] == b"SUBP":
        comp = struct.unpack_from("<H", blk, pos + 6)[0] & 0xFF
        flags = struct.unpack_from("<I", blk, pos + 8)[0]
        size = struct.unpack_from("<I", blk, pos + 16)[0]
        payload = blk[pos + 20:pos + 20 + size]
        if len(payload) < 20:
            break
        subps.append((comp, flags, payload))
        pos += 20 + size
    return base_payload, subps


def split_vbuf(blk):
    """Backwards-compatible wrapper: (base_payload, [(comp, payload), ...])."""
    base, full = split_vbuf_full(blk)
    return base, [(c, p) for c, _f, p in full]


def head(payload):
    """(tag, count, A, B, d0, d1) of a LZPlus payload."""
    tag, count, a, b = struct.unpack_from("<IIII", payload, 0)
    d0, d1 = struct.unpack_from("<HH", payload, 16)
    return tag, count, a, b, d0, d1


def decode_bases(data, n):
    """Base-code stream -> base[j] (see 0x6603B0).  Returns (table, bytes used)."""
    tbl = [0] * n
    p = 0
    for j in range(2, n):
        v = data[p]
        p += 1
        if v == 0:
            tbl[j] = j - 1
        else:
            tbl[j] = j - (((v & 0x7F) << 8) | data[p])
            p += 1
    return tbl, p


def decode_positions(delta_u16, base_bytes, n):
    """q[] from the 3n signed deltas and the base table, then dequantise.

    u16[0] of the stream is not a plain divisor: it is the field mask
    2**bits - 1 (observed 32767 / 16383 / 8191 = 15 / 14 / 13 bit).  Deltas are
    two's-complement in that width and the accumulation wraps mod 2**bits.
    """
    import numpy as np
    u16 = np.frombuffer(delta_u16, dtype="<u2")
    scale = int(u16[0])
    mask = scale if scale and (scale & (scale + 1)) == 0 else 0x7FFF
    half = (mask + 1) >> 1
    bbox = np.frombuffer(delta_u16[2:26], dtype="<f4").astype(np.float64)
    body = u16[14:14 + 3 * n].astype(np.int64).reshape(n, 3)
    tbl, _used = decode_bases(base_bytes, n)
    q = np.zeros((n, 3), dtype=np.int64)
    q[0] = body[0]
    for j in range(1, n):
        d = body[j]
        d = np.where(d >= half, d - mask - 1, d)
        q[j] = (q[tbl[j]] + d) & mask
    pos = bbox[:3] + q / float(mask) * (bbox[3:] - bbox[:3])
    return pos, scale, bbox, q


def main():
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import spkmesh
    s = spkmesh.Spk(_emu.SPK)
    vbuf = [v for v in s.vbufs if v[0] == 90937448][0]
    blk = s.vstream[vbuf[0]:vbuf[0] + vbuf[1]]
    base_payload, subps = split_vbuf(blk)
    print("vbuf %d bytes, inline %d bytes, %d SUBP blocks: %s" % (
        len(blk), len(base_payload), len(subps),
        [hex(head(p)[0]) for _i, p in subps]))

    d = LzPlus(verbose=True)
    tag, bcount, *_ = head(base_payload)
    bases = d.decode(base_payload, bcount, 1)
    tag, count, *_ = head(subps[0][1])
    deltas = d.decode(subps[0][1], count, 2)
    print("bases=%d bytes (used %d), deltas=%d bytes" % (
        len(bases), decode_bases(bases, 1640)[1], len(deltas)))
    pos, scale, bbox, q = decode_positions(deltas, bases, 1640)
    print("scale=%d bbox=%s..%s" % (scale, bbox[:3].round(2), bbox[3:].round(2)))
    print("first 3:", q[:3].tolist())
    print("bbox of decoded:", pos.min(axis=0).round(2), pos.max(axis=0).round(2))


if __name__ == "__main__":
    main()
