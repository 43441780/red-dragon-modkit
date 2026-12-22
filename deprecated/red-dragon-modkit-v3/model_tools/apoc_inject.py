"""Inject a foreign model (C&C Generals APOC) into mesh_all.spk as the T-80.

    python tools\\apoc_inject.py <apoc.w3dg> [mesh-path-substring]

Everything is stored uncompressed with the delta flag cleared, so the engine
copies the values straight through and no compressor is needed.  The target mesh
keeps its own vertex layout (same SUBP headers, same stride); only the payloads
and the index buffer are replaced and its subpart count is lowered to one.
"""
import os
import struct
import sys
import zlib

import numpy as np

sys.path.insert(0, r"D:\DeepSeek Harnees\WarGame Red Dragon\tools")
import ibuf as ibufmod
import spkmesh

SPK = os.environ.get("APOC_SRC") or r"D:\DeepSeek Harnees\WarGame Red Dragon\extract\mesh_all.spk"
OUT = os.environ.get("APOC_OUT") or r"D:\DeepSeek Harnees\WarGame Red Dragon\exported\mesh_all_apoc.spk"


def read_w3dg(path):
    with open(path, "rb") as f:
        data = f.read()
    if data[:4] != b"W3DG":
        raise ValueError("bad magic")
    nv, nt, nparts = struct.unpack_from("<III", data, 4)
    off = 16
    pos = np.frombuffer(data, "<f4", nv * 3, off).reshape(nv, 3).astype(np.float64)
    off += nv * 12
    nrm = np.frombuffer(data, "<f4", nv * 3, off).reshape(nv, 3).astype(np.float64)
    off += nv * 12
    uv = np.frombuffer(data, "<f4", nv * 2, off).reshape(nv, 2).astype(np.float64)
    off += nv * 8
    idx = np.frombuffer(data, "<u4", nt * 3, off).reshape(nt, 3).astype(np.int64)
    return pos, nrm, uv, idx, nparts


def split_blocks(blk):
    nsub = blk[9]
    inline_len = struct.unpack_from("<I", blk, 12)[0]
    inline = blk[16:16 + inline_len]
    pos = 16 + inline_len
    pos += (-pos) % 4
    blocks = []
    for _ in range(nsub):
        if blk[pos:pos + 4] != b"SUBP":
            raise ValueError("expected SUBP at %d" % pos)
        head12 = blk[pos + 4:pos + 16]
        comp = struct.unpack_from("<H", blk, pos + 6)[0] & 0xFF
        flags = struct.unpack_from("<I", blk, pos + 8)[0]
        size = struct.unpack_from("<I", blk, pos + 16)[0]
        payload = blk[pos + 20:pos + 20 + size]
        blocks.append((head12, comp, flags, payload))
        pos += 20 + size
        pos += (-pos) % 4
    return inline, blocks, nsub


def build_vbuf(orig_blk, blocks, payloads):
    """New VBUF: same header/flags/stride, cleared delta flags, fresh payloads."""
    n = len(payloads["pos"]) // 6
    inline = struct.pack("<II", (0x88 << 16) | 0x1401, max(n - 1, 1)) + b"\0" * max(n - 1, 1)
    if os.environ.get("APOC_KEEP_INLINE") == "1":
        try:
            inline = split_blocks(orig_blk)[0]
        except Exception:
            pass
    # "VBUF" + flags + unknown + inline_len + inline  (stride and subp count live
    # inside the flags word: byte 7 = stride, byte 9 = subp count)
    out = bytearray(b"VBUF" + orig_blk[4:12] + struct.pack("<I", len(inline)))
    out[9] = len(blocks)
    out += inline
    while len(out) % 4:
        out.append(0)
    for head12, comp, flags, _p in blocks:
        h = bytearray(head12)
        fl = struct.unpack_from("<I", h, 4)[0] & ~0x2      # clear delta
        if comp == 2 and os.environ.get("APOC_KEEP_POS_DELTA") == "1":
            fl |= 0x2                                  # keep position delta
        if os.environ.get("APOC_RAW_FLAGS") == "1":
            fl &= ~0x400                                  # clear compressed flag
        struct.pack_into("<I", h, 4, fl)
        aoff = (fl >> 24) & 0x7F
        if comp == 2:
            body = payloads["pos"]
            payload = bytes([0x01, 0x14, 0x90, 0x00]) + struct.pack("<I", len(body) // 2) + body
        elif comp == 6:
            body = payloads["uv"]
            payload = bytes([0x01, 0x14, 0x8D, 0x00]) + struct.pack("<I", len(body) // 2) + body
        else:
            body = payloads["attr"][aoff]
            payload = bytes([0x01, 0x14, 0x88, 0x00]) + struct.pack("<I", len(body)) + body
        while len(out) % 4:
            out.append(0)
        out += b"SUBP" + bytes(h) + struct.pack("<I", len(payload)) + payload
    while len(out) % 4:
        out.append(0)
    return bytes(out)


def main():
    apoc = sys.argv[1] if len(sys.argv) > 1 else \
        r"D:\DeepSeek Harnees\Generals\w3dTest\apoc.w3dg"
    needle = sys.argv[2] if len(sys.argv) > 2 else "urss\\t-80\\"
    pos, nrm, uv, idx, nparts = read_w3dg(apoc)
    print("apoc: verts=%d tris=%d parts=%d bbox=%s..%s" % (
        len(pos), len(idx), nparts, np.round(pos.min(0), 1), np.round(pos.max(0), 1)))

    w = spkmesh.Spk(SPK)
    tgt = [m for m in w.meshes if needle.lower() in m.path.lower()]
    if not tgt:
        raise SystemExit("mesh not found: " + needle)
    mesh = tgt[0]
    subs = w.subparts(mesh)
    vbuf_index, ibuf_index = subs[0][3], subs[0][2]
    off, size, vcount, vtype = w.vbufs[vbuf_index]
    blk = w.vstream[off:off + size]
    inline, blocks, nsub = split_blocks(blk)
    print("target %s\n  vbuf %d stride=%d type=%d verts=%d blocks=%d" % (
        mesh.path, vbuf_index, blk[7], vtype, vcount, nsub))
    for h, comp, flags, p in blocks:
        print("     comp=%d off=%d delta=%d payload=%d" % (
            comp, (flags >> 24) & 0x7F, (flags >> 1) & 1, len(p)))

    # scale to the target's length, centre it, drop it on the ground
    lo, hi = pos.min(0), pos.max(0)
    size3 = hi - lo
    tb_lo = np.array(mesh.bbox_min, dtype=np.float64)
    tb_hi = np.array(mesh.bbox_max, dtype=np.float64)
    tb_size = tb_hi - tb_lo
    s = float(tb_size[0] / size3[0])
    pos = (pos - lo) * s
    pos[:, 0] -= tb_size[0] / 2.0
    pos[:, 1] -= (size3[1] * s) / 2.0
    pos[:, 2] -= pos[:, 2].min()
    lo2, hi2 = pos.min(0), pos.max(0)
    print("  scale %.3f -> bbox %s .. %s" % (s, np.round(lo2, 1), np.round(hi2, 1)))

    n = len(pos)
    S = 32767
    bbox = (lo2[0], lo2[1], lo2[2], hi2[0], hi2[1], hi2[2])
    q = np.zeros((n, 3), np.int64)
    for k in range(3):
        span = hi2[k] - lo2[k]
        if span:
            q[:, k] = np.clip(np.round((pos[:, k] - lo2[k]) / span * S), 0, S).astype(np.int64)
    pos_payload = struct.pack("<H", S) + struct.pack("<6f", *bbox) + b"\0\0" + \
        q.astype("<u2").tobytes()

    nv = np.clip(np.round(nrm * 127.5 + 127.5), 0, 255).astype(np.uint8)
    nrm4 = np.concatenate([nv, np.zeros((n, 1), np.uint8)], axis=1).tobytes()
    uvv = np.clip(np.round(uv * 1024.0), 0, 1023).astype("<u2").tobytes()
    uv_payload = struct.pack("<2H", S, 0) + uvv
    attr = {
        12: nrm4,
        16: np.tile(np.array([[255, 0, 0, 0]], np.uint8), (n, 1)).tobytes(),
        20: np.zeros((n, 4), np.uint8).tobytes(),
        28: np.tile(np.array([[0, 0, 255, 255]], np.uint8), (n, 1)).tobytes(),
    }
    new_vbuf = build_vbuf(blk, blocks, {"pos": pos_payload, "uv": uv_payload, "attr": attr})
    print("  new vbuf %d bytes (%d verts)" % (len(new_vbuf), n))

    flat = idx.reshape(-1).astype(np.int64)
    d = np.zeros(len(flat), np.int64)
    d[0] = flat[0]
    d[1:] = (flat[1:] - flat[:-1]) & 0xFFFF
    raw = d.astype("<u2").tobytes()
    new_ibuf = struct.pack("<I", len(raw)) + zlib.compress(raw, 9)
    print("  new ibuf %d bytes (%d indices, %d tris)" % (len(new_ibuf), len(flat), len(flat) // 3))

    # ---------------------------------------------------------------- rebuild
    dd = bytearray(w.data)
    ihoff = w.sections["Index1DBufferHeaders"][0]
    iheaders = bytearray(dd[ihoff:ihoff + w.sections["Index1DBufferHeaders"][1]])
    i_off, i_size, _ = w.sections["Index1DBufferStreams"]
    istream = bytearray(dd[i_off:i_off + i_size])
    new_i_off = len(istream)
    istream += new_ibuf
    struct.pack_into("<II", iheaders, ibuf_index * 16, new_i_off, len(new_ibuf))
    struct.pack_into("<II", iheaders, ibuf_index * 16 + 8, len(flat), w.ibufs[ibuf_index][3])

    vhoff = w.sections["Vertex1DBufferHeaders"][0]
    vheaders = bytearray(dd[vhoff:vhoff + w.sections["Vertex1DBufferHeaders"][1]])
    blocks_all = []
    for i in range(len(w.vbufs)):
        o, sz, c, t = w.vbufs[i]
        blocks_all.append(bytes(w.vstream[o:o + sz]))
    blocks_all[vbuf_index] = new_vbuf
    voff = 0
    for i, b in enumerate(blocks_all):
        struct.pack_into("<II", vheaders, i * 16, voff, len(b))
        struct.pack_into("<I", vheaders, i * 16 + 8, n if i == vbuf_index else w.vbufs[i][2])
        struct.pack_into("<I", vheaders, i * 16 + 12, w.vbufs[i][3])
        voff += len(b)
    vstream = b"".join(blocks_all)

    header = bytearray(dd[:w.header_size])
    header[ihoff:ihoff + len(iheaders)] = iheaders
    header[vhoff:vhoff + len(vheaders)] = vheaders

    content = bytearray(istream)
    while len(content) % 4:
        content.append(0)
    v_rel = len(content)
    content += vstream

    secs = dict((k, list(v)) for k, v in w.sections.items())
    secs["Index1DBufferStreams"] = [w.content_offset, len(istream), None]
    secs["Vertex1DBufferStreams"] = [w.content_offset + v_rel, len(vstream), None]
    p = 52
    for name in spkmesh.NAMES:
        o, sz, c = secs[name]
        struct.pack_into("<II", header, p, o, sz)
        p += 8
        if name not in ("Index1DBufferStreams", "Vertex1DBufferStreams"):
            struct.pack_into("<I", header, p, c)
            p += 4
    # draw only the first subpart, so the original track mesh stops rendering.
    # locate the (start, count) pair by value -- section offsets are not all
    # absolute in the way the table suggests.
    mm_off = w.sections["MultiMaterialMeshes"][0]
    at = mm_off + mesh.multi_material_index * 4
    start, cnt = struct.unpack_from("<HH", header, at)
    struct.pack_into("<H", header, at + 2, 1)
    print("  multi entry @0x%X: start=%d count=%d -> 1" % (at, start, cnt))
    struct.pack_into("<I", header, 12, w.header_size + len(content))
    struct.pack_into("<I", header, 44, len(content))

    out = bytes(header) + bytes(content)
    with open(OUT, "wb") as f:
        f.write(out)
    print("wrote %s (%d bytes)" % (OUT, len(out)))

    s2 = spkmesh.Spk(OUT)
    m2 = [m for m in s2.meshes if needle.lower() in m.path.lower()][0]
    subs2 = s2.subparts(m2)
    o2, sz2, c2, t2 = s2.vbufs[subs2[0][3]]
    tris = ibufmod.triangles(s2, subs2[0][2])
    print("verify: subparts=%d vbuf count=%d size=%d tris=%d maxidx=%d" % (
        len(subs2), c2, sz2, len(tris), int(tris.max())))


if __name__ == "__main__":
    main()
