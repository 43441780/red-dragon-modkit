"""Full vertex-buffer decode: positions, normals, UVs, atlas + triangles.

Everything here is driven by the SUBP headers:

    comp 2  -> 3 x uint16 (position, header = mask + 6 bbox floats + pad)
    comp 4  -> 4 x uint8  (normal / blend weights / bone indices / atlas)
    comp 6  -> 2 x uint16 (uv, header = mask + 1 value)

    flags >> 24      byte offset of the attribute inside the vertex
    flags & 2        the stream is delta coded against the VBUF base table

    python tools\\geom.py <vbuf_index> [ibuf_index]
"""
import struct
import sys

import numpy as np

from . import ibuf
from . import lzplus


def bits_of(mask):
    return (mask + 1).bit_length() - 1 if mask and (mask & (mask + 1)) == 0 else 15


def accumulate(raw, tbl, n, mask):
    """p[j] = (p[tbl[j]] + raw[j]) & mask, component-wise over the last axis."""
    out = np.zeros_like(raw)
    out[0] = raw[0]
    for j in range(1, n):
        out[j] = out[tbl[j]] + raw[j]
    return out & mask


def decode_raw(blk, vcount):
    """Plain (uncompressed) vertex buffer: vcount records of len(blk)/vcount."""
    stride = len(blk) // vcount
    a = np.frombuffer(blk[:stride * vcount], dtype=np.uint8).reshape(vcount, stride)
    pos = np.ascontiguousarray(a[:, 0:12]).view("<f4").reshape(vcount, 3)
    nrm = a[:, 12:16].astype(np.float64) / 127.5 - 1.0
    ln = np.linalg.norm(nrm, axis=1)
    ln[ln == 0] = 1
    nrm = nrm / ln[:, None]
    if stride >= 32:
        uv = np.ascontiguousarray(a[:, 20:24]).view("<i2").astype(np.float64) / 32767.0
        atlas = a[:, 28:32]
    else:
        uv = np.ascontiguousarray(a[:, 16:20]).view("<i2").astype(np.float64) / 32767.0
        atlas = None
    return {"n": vcount, "stride": stride, "pos": pos.astype(np.float64), "nrm": nrm,
            "uv": uv, "atlas": atlas, "raw_attrs": {}, "raw": True}


def decode_vbuf(blk, vcount=None, dec=None):
    """Decode one VBUF blob.  Returns a dict (pos, nrm, uv, atlas, ...)."""
    dec = dec or lzplus.LzPlus()
    if blk[:4] != b"VBUF":
        if not vcount:
            raise ValueError("raw buffer needs a vertex count")
        return decode_raw(blk, vcount)
    base_payload, subps = lzplus.split_vbuf_full(blk)
    if not subps:
        raise ValueError("no SUBP blocks")
    stride = blk[7]

    ptag, pcount, *_ = lzplus.head(subps[0][2])
    n = (pcount - 14) // 3
    if vcount and vcount != n:
        raise ValueError("vertex count mismatch %d != %d" % (n, vcount))

    _btag, bcount, *_ = lzplus.head(base_payload)
    bases = dec.decode(base_payload, bcount, 1)
    tbl, _used = lzplus.decode_bases(bases, n)
    tbl = np.asarray(tbl, dtype=np.int64)

    out = {"n": n, "stride": stride, "pos": None, "nrm": None, "uv": None,
           "atlas": None, "raw_attrs": {}}

    for comp, flags, payload in subps:
        off = flags >> 24
        delta = bool(flags & 2)
        tag, cnt, *_ = lzplus.head(payload)
        if comp == 2:
            raw = dec.decode(payload, cnt, 2)
            # mask (u16) then the 6 bbox floats are byte aligned right after it
            mask = int(struct.unpack_from("<H", raw, 0)[0])
            if not mask or (mask & (mask + 1)):
                mask = 0x7FFF
            bbox = np.frombuffer(raw[2:26], dtype="<f4").astype(np.float64)
            body = np.frombuffer(raw[28:28 + 6 * n], dtype="<u2").astype(np.int64).reshape(n, 3)
            q = accumulate(body, tbl, n, mask) if delta else body
            out["pos"] = bbox[:3] + q / float(mask) * (bbox[3:] - bbox[:3])
            out["pos_mask"] = mask
            out["bbox"] = bbox
        elif comp == 4:
            b = np.frombuffer(dec.decode(payload, cnt, 1), dtype=np.uint8).reshape(n, 4)
            b = accumulate(b, tbl, n, 0xFF) if delta else b
            if off == 12 and out["nrm"] is None:
                v = b[:, :3].astype(np.float64) / 127.5 - 1.0
                ln = np.linalg.norm(v, axis=1)
                ln[ln == 0] = 1
                out["nrm"] = v / ln[:, None]
            elif off + 4 == stride and out["atlas"] is None:
                out["atlas"] = b
            else:
                out["raw_attrs"][off] = b
        elif comp == 6:
            # 2 x uint16 per vertex, but the values are 10-bit: the stream carries
            # them in 13-bit symbols (the LZ codec width), and the reconstruction
            # wraps at 1024 and divides by 1024.  Using the stream's 8191 mask
            # collapses the whole mesh into one 1/8 tile of the atlas.
            raw = dec.decode(payload, cnt, 2)
            mask = 1023
            body = np.frombuffer(raw, dtype="<u2")[2:2 + 2 * n].astype(np.int64).reshape(n, 2)
            uv = accumulate(body, tbl, n, mask) if delta else (body & mask)
            out["uv"] = uv.astype(np.float64) / float(mask + 1)
    return out


def mesh_geometry(spk, mesh, dec=None, cache=None):
    """All subparts of a mesh -> [(pos, nrm, uv, tris), ...]."""
    dec = dec or lzplus.LzPlus()
    parts = []
    for rec in spk.subparts(mesh):
        ib, vb = rec[2], rec[3]
        off, size, count, typ = spk.vbufs[vb]
        key = off
        if cache is not None and key in cache:
            g = cache[key]
        else:
            blk = spk.vstream[off:off + size]
            g = decode_vbuf(blk, count, dec)
            if cache is not None:
                cache[key] = g
        tris = ibuf.triangles(spk, ib)
        if len(tris) and tris.max() >= g["n"]:
            tris = tris[tris.max(1) < g["n"]]
        parts.append((g["pos"], g["nrm"], g["uv"], tris, g))
    return parts


def main():
    from . import spkmesh
    vb = int(sys.argv[1]) if len(sys.argv) > 1 else 5862
    ib = int(sys.argv[2]) if len(sys.argv) > 2 else 4741
    s = spkmesh.Spk(lzplus._emu.SPK)
    off, size, count, typ = s.vbufs[vb]
    g = decode_vbuf(s.vstream[off:off + size], count)
    print("vbuf %d: n=%d stride=%d pos=%s nrm=%s uv=%s atlas=%s attrs=%s" % (
        vb, g["n"], g["stride"],
        None if g["pos"] is None else g["pos"].shape,
        None if g["nrm"] is None else g["nrm"].shape,
        None if g["uv"] is None else g["uv"].shape,
        None if g["atlas"] is None else g["atlas"].shape,
        sorted(g["raw_attrs"])))
    if g["nrm"] is not None:
        ln = np.linalg.norm(g["nrm"], axis=1)
        print("  |n| mean=%.3f  min=%.3f  max=%.3f" % (ln.mean(), ln.min(), ln.max()))
    if g["uv"] is not None:
        print("  uv range %s .. %s" % (np.round(g["uv"].min(0), 3), np.round(g["uv"].max(0), 3)))
    tri = ibuf.triangles(s, ib)
    print("  tris=%d  max index=%d" % (len(tri), tri.max()))


if __name__ == "__main__":
    main()

def uv_atlas(uv, atlas):
    """Map [0,1] UVs into the sub-rectangle selected by TexPackedAtlas0_4ubn.

    The attribute is (u0, v0, du, dv) in 1/256 units, where du/dv are the span
    minus one: [0,0,255,255] means the whole texture (an identity mapping),
    [0,0,31,31] the first cell of an 8x8 tile grid.  Shared atlases (the
    *_low LODs) pack dozens of unrelated units into one texture and each mesh
    picks its own cell with this attribute.
    """
    if atlas is None or uv is None:
        return uv
    a = np.asarray(atlas, dtype=np.float32)
    origin = a[:, 0:2] / 256.0
    span = (a[:, 2:4] + 1.0) / 256.0
    return origin + uv * span
