"""Inject a Blender/OBJ test mesh into Wargame's shipped T-80 mesh path.

Stage-3 proof: read a self-built OBJ, rebuild the target model's vertex/index
buffers while preserving its vertex layout and skeleton/material indices, then
splice the mesh + pristine skeleton packs into a test .dat.

    python tools/bigmek_obj_inject.py --obj exported/model3d/smoke.obj \
        --target "urss\\t-80\\" --out-spk exported/model3d/test_mesh.spk \
        --out-dat exported/model3d/test_mesh.dat

This is a test replacement, not a general new-model path registration.
"""
import argparse
import os
import struct
import subprocess
import sys
import zlib

import numpy as np

ROOT = r"D:\DeepSeek Harnees\WarGame Red Dragon"
sys.path.insert(0, os.path.join(ROOT, "tools"))
import apoc_inject as AI
import geom
import ibuf as ibufmod
import lzplus
import spkmesh

BASE_MESH = os.path.join(ROOT, "exported", "_base_mesh.spk")
BASE_DAT = os.path.join(ROOT, "exported", "ZZ_1_131544.orig")
SKEL_ALL = os.path.join(ROOT, "exported", "_skeleton_all.spk")
SKEL_US = os.path.join(ROOT, "exported", "_skeleton_us.spk")
DAT_SPLICE = os.path.join(ROOT, "tools", "dat_splice_multi.py")
MESH_ENTRY = r"pc\mesh\pack\gfxdescriptor\mesh_all.spk"
SKEL_ENTRY = r"pc\mesh\pack\gfxdescriptor\skeleton_all.spk"
SKEL_US_ENTRY = r"pc\mesh\pack\gfxdescriptor\skeleton_us.spk"


def read_obj(path):
    pos, nrm, uv = [], [], []
    faces = []
    with open(path, encoding="utf-8", errors="replace") as fh:
        for line in fh:
            p = line.split()
            if not p:
                continue
            if p[0] == "v" and len(p) >= 4:
                pos.append([float(p[1]), float(p[2]), float(p[3])])
            elif p[0] == "vn" and len(p) >= 4:
                nrm.append([float(p[1]), float(p[2]), float(p[3])])
            elif p[0] == "vt" and len(p) >= 3:
                uv.append([float(p[1]), float(p[2])])
            elif p[0] == "f":
                tri = []
                for tok in p[1:]:
                    bits = tok.split("/")
                    vi = int(bits[0]) - 1
                    ti = int(bits[1]) - 1 if len(bits) > 1 and bits[1] else None
                    ni = int(bits[2]) - 1 if len(bits) > 2 and bits[2] else None
                    tri.append((vi, ti, ni))
                # triangulate fan
                for k in range(1, len(tri) - 1):
                    faces.append((tri[0], tri[k], tri[k + 1]))
    return (np.asarray(pos, np.float64) if pos else np.zeros((0, 3)),
            np.asarray(nrm, np.float64) if nrm else None,
            np.asarray(uv, np.float64) if uv else None,
            faces)


def normalize_obj(pos, target_bbox):
    """Fit obj into a target bbox. Blender Y-up OBJ -> Wargame Z-up."""
    p = pos.copy()
    # Blender OBJ is Y-up; engine target is Z-up.
    p = np.stack([p[:, 0], -p[:, 2], p[:, 1]], axis=1)
    lo, hi = p.min(0), p.max(0)
    d = np.maximum(hi - lo, 1e-6)
    tb_lo = np.asarray(target_bbox[0], np.float64)
    tb_hi = np.asarray(target_bbox[1], np.float64)
    tsize = tb_hi - tb_lo
    scale = float(min(tsize[0] / d[0], tsize[1] / d[1], tsize[2] / d[2]))
    p = (p - (lo + hi) * 0.5) * scale
    # center on target, drop on ground
    p[:, 0] += (tb_lo[0] + tb_hi[0]) * 0.5
    p[:, 1] += (tb_lo[1] + tb_hi[1]) * 0.5
    p[:, 2] += tb_lo[2] - p[:, 2].min()
    return p


def build_pack(mesh_pack, target_needle, obj_path, flip=False, subpart=0, keep_subparts=False, uv_center=False):
    pos, nrm, uv, faces = read_obj(obj_path)
    if len(pos) == 0 or not faces:
        raise ValueError("OBJ has no geometry: " + obj_path)
    w = spkmesh.Spk(data=bytes(mesh_pack)) if isinstance(mesh_pack, (bytes, bytearray)) else spkmesh.Spk(mesh_pack)
    tgt = [m for m in w.meshes if target_needle.lower() in m.path.lower()]
    if not tgt:
        raise ValueError("target mesh not found: " + target_needle)
    mesh = tgt[0]
    subs = w.subparts(mesh)
    if subpart < 0 or subpart >= len(subs):
        raise ValueError("subpart %d out of range (%d)" % (subpart, len(subs)))
    vbuf_index, ibuf_index = subs[subpart][3], subs[subpart][2]
    off, size, vcount, vtype = w.vbufs[vbuf_index]
    blk = w.vstream[off:off + size]
    inline, blocks, nsub = AI.split_blocks(blk)

    # Fit to the target subpart bbox, not the whole model bbox (tracks+body).
    sub_rec = subs[subpart]
    toff, tsize, tcount, ttype = w.vbufs[sub_rec[3]]
    tg = geom.decode_vbuf(w.vstream[toff:toff + tsize], tcount, lzplus.shared())
    sub_lo = tg["pos"].min(0)
    sub_hi = tg["pos"].max(0)
    pos = normalize_obj(pos, (sub_lo, sub_hi))
    n = len(pos)
    # UVs: if OBJ lacks vt, use 0; Blender exports vt for primitives
    if uv is None:
        uv = np.zeros((n, 2), np.float64)
    # OBJ vt only indexes per-corner; our injector builds one vertex per OBJ v.
    # Use the first UV encountered for each vertex for this smoke test.
    uv_per_v = np.zeros((n, 2), np.float64)
    seen = np.zeros(n, dtype=bool)
    for tri in faces:
        for vi, ti, _ni in tri:
            if ti is not None and 0 <= ti < len(uv) and not seen[vi]:
                uv_per_v[vi] = uv[ti]
                seen[vi] = True
    if uv_center:
        uv_per_v = np.full((n, 2), 0.5, np.float64)
    uvv = np.clip(np.round(uv_per_v * 1024.0), 0, 1023).astype("<u2").tobytes()
    uv_payload = struct.pack("<2H", 32767, 0) + uvv

    lo, hi = pos.min(0), pos.max(0)
    bbox = (float(lo[0]), float(lo[1]), float(lo[2]),
            float(hi[0]), float(hi[1]), float(hi[2]))
    S = 32767
    q = np.zeros((n, 3), np.int64)
    for k in range(3):
        span = hi[k] - lo[k]
        if span:
            q[:, k] = np.clip(np.round((pos[:, k] - lo[k]) / span * S), 0, S).astype(np.int64)
    if os.environ.get("BIGMEK_DELTA_POS") == "1":
        d = np.zeros_like(q)
        d[0] = q[0]
        d[1:] = (q[1:] - q[:-1]) & 0x7FFF
        q = d
    pos_payload = struct.pack("<H", S) + struct.pack("<6f", *bbox) + b"\0\0" + \
        q.astype("<u2").tobytes()

    if nrm is not None and len(nrm) == n:
        nv = np.clip(np.round(nrm * 127.5 + 127.5), 0, 255).astype(np.uint8)
    else:
        nv = np.tile(np.array([128, 128, 255], np.uint8), (n, 1))
    nrm4 = np.concatenate([nv, np.zeros((n, 1), np.uint8)], axis=1).tobytes()

    # One rigid bone (0) for all vertices; target material remap maps to chassis-ish.
    attr = {
        12: nrm4,
        16: np.tile(np.array([[255, 0, 0, 0]], np.uint8), (n, 1)).tobytes(),
        20: np.zeros((n, 4), np.uint8).tobytes(),
        28: np.tile(np.array([[0, 0, 255, 255]], np.uint8), (n, 1)).tobytes(),
    }
    # Some targets may not have every attr offset; fill missing from target blocks.
    for _h, comp, fl, _p in blocks:
        if comp == 4:
            ao = (fl >> 24) & 0x7F
            if ao not in attr:
                attr[ao] = np.zeros((n, 4), np.uint8).tobytes()
    new_vbuf = AI.build_vbuf(blk, blocks, {"pos": pos_payload, "uv": uv_payload, "attr": attr})

    # Index buffer: OBJ face vertex indices, delta/zlib same as apoc_inject.
    tri_idx = [[i[0] for i in tri] for tri in faces]
    if flip:
        tri_idx = [list(reversed(t)) for t in tri_idx]
    flat = np.asarray([i for tri in tri_idx for i in tri], dtype=np.int64)
    d = np.zeros(len(flat), np.int64)
    d[0] = flat[0]
    d[1:] = (flat[1:] - flat[:-1]) & 0xFFFF
    raw = d.astype("<u2").tobytes()
    new_ibuf = struct.pack("<I", len(raw)) + zlib.compress(raw, 9)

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
    blocks_all = [bytes(w.vstream[o:o + sz]) for o, sz, c, t in w.vbufs]
    blocks_all[vbuf_index] = new_vbuf
    voff = 0
    for i, b in enumerate(blocks_all):
        struct.pack_into("<II", vheaders, i * 16, voff, len(b))
        struct.pack_into("<I", vheaders, i * 16 + 8, n if i == vbuf_index else w.vbufs[i][2])
        struct.pack_into("<I", vheaders, i * 16 + 12, w.vbufs[i][3])
        voff += len(b)
    vstream = b"".join(blocks_all)

    # Update the dictionary's bbox for this mesh; the engine/card camera may use it.
    struct.pack_into("<6f", dd, mesh.offset + 8,
                     float(lo[0]), float(lo[1]), float(lo[2]),
                     float(hi[0]), float(hi[1]), float(hi[2]))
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
    if not keep_subparts:
        mm_off = w.sections["MultiMaterialMeshes"][0]
        at = mm_off + mesh.multi_material_index * 4
        start, cnt = struct.unpack_from("<HH", header, at)
        # Keep only the selected subpart, and copy its single-material record
        # into the first slot so the renderer actually references the new VBUF.
        sm_off = w.sections["SingleMaterialMeshes"][0]
        src_rec = start + subpart
        rec_bytes = bytes(header[sm_off + src_rec * 12: sm_off + src_rec * 12 + 12])
        header[sm_off + start * 12: sm_off + start * 12 + 12] = rec_bytes
        struct.pack_into("<HH", header, at, start, 1)
    struct.pack_into("<I", header, 12, w.header_size + len(content))
    struct.pack_into("<I", header, 44, len(content))
    out = bytes(header) + bytes(content)
    if os.environ.get("BIGMEK_FAST_VERIFY") == "1":
        # Fast path: avoid a second full 150 MB SPK parse; results are derived
        # from the already-built buffers.  Full verification remains default.
        info = {
            "target": mesh.path,
            "vertices": n,
            "triangles": len(faces),
            "subparts": (len(subs) if keep_subparts else 1),
            "subpart": subpart,
            "max_index": int(n - 1),
            "bbox": [round(float(x), 1) for x in list(mesh.bbox_min) + list(mesh.bbox_max)],
            "verified": False,
        }
        return out, info
    # Verify target mesh now decodes.
    s2 = spkmesh.Spk(data=out)
    m2 = [m for m in s2.meshes if target_needle.lower() in m.path.lower()][0]
    subs2 = s2.subparts(m2)
    tris = ibufmod.triangles(s2, subs2[0][2])
    info = {"target": m2.path, "vertices": n, "triangles": len(faces), "subparts": len(subs2),
            "subpart": subpart,
            "max_index": int(tris.max()) if len(tris) else 0,
            "bbox": [round(float(x), 1) for x in list(m2.bbox_min) + list(m2.bbox_max)],
            "verified": True}
    return out, info


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--obj", default=os.path.join(ROOT, "exported", "model3d", "smoke.obj"))
    ap.add_argument("--mesh-pack", default=BASE_MESH, help="input mesh pack (for chaining LODs)")
    ap.add_argument("--target", default="urss\\t-80\\")
    ap.add_argument("--out-spk", default=os.path.join(ROOT, "exported", "model3d", "test_mesh.spk"))
    ap.add_argument("--out-dat", default=os.path.join(ROOT, "exported", "model3d", "test_mesh.dat"))
    ap.add_argument("--no-dat", action="store_true")
    ap.add_argument("--flip", action="store_true", help="reverse triangle winding")
    ap.add_argument("--subpart", type=int, default=0, help="target subpart index (default 0)")
    ap.add_argument("--keep-subparts", action="store_true", help="do not collapse to one subpart")
    ap.add_argument("--uv-center", action="store_true", help="force all UVs to 0.5,0.5 for opaque material test")
    args = ap.parse_args()
    out, info = build_pack(args.mesh_pack, args.target, args.obj, args.flip,
                           args.subpart, args.keep_subparts, args.uv_center)
    os.makedirs(os.path.dirname(args.out_spk), exist_ok=True)
    with open(args.out_spk, "wb") as fh:
        fh.write(out)
    print("injected:", info, "spk", len(out), "->", args.out_spk)
    if not args.no_dat:
        subprocess.run([sys.executable, DAT_SPLICE, BASE_DAT, args.out_dat,
                        MESH_ENTRY, args.out_spk,
                        SKEL_ENTRY, SKEL_ALL,
                        SKEL_US_ENTRY, SKEL_US], check=True, cwd=ROOT)
        print("dat ->", args.out_dat)
    return 0


if __name__ == "__main__":
    sys.exit(main())
