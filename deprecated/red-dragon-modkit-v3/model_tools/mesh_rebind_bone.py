"""Rebind a subset of mesh vertices from one local bone index to another.

Used to bind a visible mesh part to the custom skeleton bone in a new-path model.
"""
import os
import struct
import sys

import numpy as np

ROOT = r"D:\DeepSeek Harnees\WarGame Red Dragon"
sys.path.insert(0, ROOT + r"\tools")
import apoc_inject as AI
import geom
import lzplus
import pack_sections
import spkmesh


def main(src, needle, src_idx, dst_idx, out):
    src_idx, dst_idx = int(src_idx), int(dst_idx)
    w = spkmesh.Spk(src)
    mesh = [m for m in w.meshes if needle.lower() in m.path.lower()][0]
    rec = w.subparts(mesh)[0]
    vbuf = rec[3]
    off, size, count, typ = w.vbufs[vbuf]
    blk = w.vstream[off:off + size]
    inline, blocks, nsub = AI.split_blocks(blk)
    g = geom.decode_vbuf(blk, count, lzplus.shared())
    pos = np.asarray(g["pos"], np.float64)
    n = len(pos)
    lo, hi = pos.min(0), pos.max(0)
    S = 32767
    q = np.zeros((n, 3), np.int64)
    for k in range(3):
        span = hi[k] - lo[k]
        if span:
            q[:, k] = np.clip(np.round((pos[:, k] - lo[k]) / span * S), 0, S).astype(np.int64)
    # delta encode
    d = np.zeros_like(q)
    d[0] = q[0]
    d[1:] = (q[1:] - q[:-1]) & 0x7FFF
    pos_payload = struct.pack("<H", S) + struct.pack("<6f", *lo, *hi) + b"\0\0" + d.astype("<u2").tobytes()
    uv = np.clip(np.round(np.asarray(g["uv"]) * 1024.0), 0, 1023).astype("<u2").tobytes()
    uv_payload = struct.pack("<2H", 32767, 0) + uv
    nv = np.clip(np.round(np.asarray(g["nrm"], np.float64) * 127.5 + 127.5), 0, 255).astype(np.uint8)
    nrm4 = np.concatenate([nv[:, :3], np.zeros((n, 1), np.uint8)], axis=1).tobytes()
    attr = {12: nrm4}
    raw = g.get("raw_attrs") or {}
    for aoff, arr in raw.items():
        attr[int(aoff)] = np.asarray(arr, np.uint8).tobytes()
    for _h, comp, fl, _p in blocks:
        if comp == 4:
            aoff = (fl >> 24) & 0x7F
            if aoff not in attr:
                attr[aoff] = np.zeros((n, 4), np.uint8).tobytes()
    idx = np.frombuffer(attr[20], np.uint8).reshape(n, 4).copy()
    mask = np.ones(n, dtype=bool) if src_idx < 0 else (idx[:, 0] == src_idx)
    idx[mask, :] = [dst_idx, 0, 0, 0]
    attr[20] = idx.tobytes()
    new_vbuf = AI.build_vbuf(blk, blocks, {"pos": pos_payload, "uv": uv_payload, "attr": attr})
    # append vbuf and update header
    vh_off, vh_size, _ = w.sections["Vertex1DBufferHeaders"]
    headers = bytearray(w.data[vh_off:vh_off + vh_size])
    voff, vsize, _ = w.sections["Vertex1DBufferStreams"]
    stream = bytearray(w.data[voff:voff + vsize])
    while len(stream) % 16:
        stream.append(0)
    new_off = len(stream)
    stream += new_vbuf
    struct.pack_into("<4I", headers, vbuf * 16, new_off, len(new_vbuf), n, typ)
    new_blob = pack_sections.rewrite(w.data, {
        "Vertex1DBufferHeaders": bytes(headers),
        "Vertex1DBufferStreams": bytes(stream),
    })
    open(out, "wb").write(new_blob)
    s2 = spkmesh.Spk(out)
    print("wrote", out, len(new_blob), "mesh", needle, "bound", int(mask.sum()), "verts",
          "src", src_idx, "->", dst_idx)
    return 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:6]))
