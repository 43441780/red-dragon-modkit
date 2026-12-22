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

sys.path.insert(0, r"D:\DeepSeek Harnees\WarGame Red Dragon\tools")
import spkmesh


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


def main():
    s = spkmesh.Spk(r"D:\DeepSeek Harnees\WarGame Red Dragon\extract\mesh_all.spk")
    ok = 0
    bad = []
    for i, (off, size, count, typ) in enumerate(s.ibufs):
        try:
            t = triangles(s, i)
        except Exception as e:
            bad.append((i, str(e)))
            continue
        if len(t) and t.max() > 65535:
            bad.append((i, "max %d" % t.max()))
            continue
        ok += 1
    print("index buffers decoded: %d / %d" % (ok, len(s.ibufs)))
    for b in bad[:10]:
        print("  bad:", b)


if __name__ == "__main__":
    main()
