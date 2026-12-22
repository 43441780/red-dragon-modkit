"""Robust index-buffer decoding for .spk packs.

Layout: u32 decompressed_size + zlib stream of u16 *deltas*.
    index[i] = cumsum(delta[i]) mod 65536

spkmesh.indices() guesses the zlib offset from the first byte, which breaks when
the size field happens to start with 0x78; this module tests the offset instead.

    python tools\\ibuf.py      # self-check over all buffers
"""
import sys
import zlib

import numpy as np


from . import spkmesh


def raw_indices(spk, index):
    off, size, count, typ = spk.ibufs[index]
    raw = spk.istream[off:off + size]
    for shift in (4, 0):
        if size <= shift + 2:
            continue
        try:
            d = zlib.decompressobj(15)
            out = d.decompress(raw[shift:]) + d.flush()
        except zlib.error:
            continue
        if len(out) >= count * 2:
            return np.frombuffer(out[:count * 2], dtype="<u2")
    return np.frombuffer(raw[:count * 2], dtype="<u2")


def triangles(spk, index):
    d = raw_indices(spk, index).astype(np.int64)
    idx = np.cumsum(d) % 65536
    return idx[:len(idx) - len(idx) % 3].reshape(-1, 3)
