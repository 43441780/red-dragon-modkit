"""Import a rigged JSON mesh (T-34 fixture first) into an existing SPK mesh path.

Unlike ``bigmek_obj_inject.py`` this preserves:
  * multiple subparts (one per rig material / face_material group)
  * per-vertex rig weights -> BlW / BlIdx
  * target material SkinningRemapping (local index mapping)
  * UVs and normals

The target model's material/subpart structure must match the rig's material list.
For T-34 the target high mesh has exactly:
    subpart 0: Standard_1, 6682 verts
    subpart 1: droite,     828 verts
and the rig has the same two materials / 7510 verts.

Usage (offline, does not install):
    python tools\\rig_import.py ^
      --rig exported\\model3d\\t34_85\\rig.json ^
      --mesh-pack exported\\_base_mesh.spk ^
      --target "rda\\t-34\\t-34.ase2ndfbin" ^
      --out-spk exported\\_t34_rig_high.spk ^
      --out-dat exported\\_t34_rig_high.dat
"""
import argparse
import json
import os
import struct
import subprocess
import sys
import zlib

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOLS = os.path.join(ROOT, "tools")
sys.path.insert(0, TOOLS)

import apoc_inject as AI
import geom
import lzplus
import mesh_materials
import pack_sections
import spkmesh

BASE_DAT = os.path.join(ROOT, "exported", "ZZ_1_131544.orig")
DEFAULT_MESH = os.path.join(ROOT, "exported", "_base_mesh.spk")
DEFAULT_SKEL_ALL = os.path.join(ROOT, "exported", "_skeleton_all.spk")
DEFAULT_SKEL_US = os.path.join(ROOT, "exported", "_skeleton_us.spk")
MESH_ENTRY = r"pc\mesh\pack\gfxdescriptor\mesh_all.spk"
SKEL_ENTRY = r"pc\mesh\pack\gfxdescriptor\skeleton_all.spk"
SKEL_US_ENTRY = r"pc\mesh\pack\gfxdescriptor\skeleton_us.spk"


def _u8(v):
    return max(0, min(255, int(v)))


def _pos_payload(pos, delta):
    lo, hi = pos.min(0), pos.max(0)
    S = 32767
    q = np.zeros(pos.shape, np.int64)
    for k in range(3):
        span = hi[k] - lo[k]
        if span:
            q[:, k] = np.clip(np.round((pos[:, k] - lo[k]) / span * S), 0, S).astype(np.int64)
    if delta:
        d = np.zeros_like(q)
        d[0] = q[0]
        d[1:] = (q[1:] - q[:-1]) & 0x7FFF
        q = d
    return struct.pack("<H", S) + struct.pack("<6f", *lo, *hi) + b"\0\0" + \
        q.astype("<u2").tobytes(), (float(lo[0]), float(lo[1]), float(lo[2]),
                                    float(hi[0]), float(hi[1]), float(hi[2]))


def _nrm_payload(nrm):
    if nrm is None or len(nrm) == 0:
        nrm = np.tile(np.array([0.0, 0.0, 1.0]), (1, 1))
    nrm = np.asarray(nrm, np.float64)
    nv = np.clip(np.round(nrm * 127.5 + 127.5), 0, 255).astype(np.uint8)
    nv4 = np.concatenate([nv[:, :3], np.zeros((len(nv), 1), np.uint8)], axis=1)
    return nv4.tobytes()


def _uv_payload(uv):
    if uv is None or len(uv) == 0:
        uv = np.zeros((1, 2), np.float64)
    uv = np.asarray(uv, np.float64)
    q = np.clip(np.round(uv * 1024.0), 0, 1023).astype("<u2")
    return struct.pack("<2H", 32767, 0) + q.tobytes()


def _weights_payload(weights, used, remap):
    """Return (BlW, BlIdx) u8 arrays for the used global vertices."""
    n = len(used)
    bw = np.zeros((n, 4), np.uint8)
    bi = np.zeros((n, 4), np.uint8)
    local_of = {int(g): i for i, g in enumerate(remap or [])}
    for row, vi in enumerate(used):
        pairs = []
        for entry in (weights[vi] if vi < len(weights) else []):
            if not isinstance(entry, (list, tuple)) or len(entry) < 2:
                continue
            g = int(entry[0])
            w = float(entry[1])
            if g in local_of and w > 0:
                pairs.append((local_of[g], w))
        if not pairs:
            # Keep a valid rigid fallback so the engine always sees a complete vertex.
            pairs = [(0, 1.0)]
        pairs.sort(key=lambda x: -x[1])
        pairs = pairs[:4]
        total = sum(w for _b, w in pairs) or 1.0
        vals = [int(round(w / total * 255.0)) for _b, w in pairs]
        # make the u8 sum exactly 255 (engine expects normalized weights)
        vals[0] += 255 - sum(vals)
        vals[0] = max(0, min(255, vals[0]))
        for k, (b, _w) in enumerate(pairs):
            bi[row, k] = min(255, b)
            bw[row, k] = vals[k]
    return bw.tobytes(), bi.tobytes()


def _build_vbuf(blk, pos, nrm, uv, bw, bidx):
    inline, blocks, nsub = AI.split_blocks(blk)
    pos_payload, bbox = _pos_payload(pos, delta=True)
    attr = {
        12: _nrm_payload(nrm),
        16: bw,
        20: bidx,
        28: np.tile(np.array([[0, 0, 255, 255]], np.uint8), (len(pos), 1)).tobytes(),
    }
    for _h, comp, fl, _p in blocks:
        if comp == 4:
            aoff = (fl >> 24) & 0x7F
            if aoff not in attr:
                attr[aoff] = np.zeros((len(pos), 4), np.uint8).tobytes()
    # The target's position stream is delta-coded; keep that flag.
    old = os.environ.get("APOC_KEEP_POS_DELTA")
    os.environ["APOC_KEEP_POS_DELTA"] = "1"
    try:
        new = AI.build_vbuf(blk, blocks, {"pos": pos_payload, "uv": _uv_payload(uv),
                                          "attr": attr})
    finally:
        if old is None:
            os.environ.pop("APOC_KEEP_POS_DELTA", None)
        else:
            os.environ["APOC_KEEP_POS_DELTA"] = old
    return new, bbox


def _build_ibuf(faces, used_map):
    if not len(faces):
        raise SystemExit("empty face group")
    flat = []
    for tri in faces:
        flat.extend([used_map[int(v)] for v in tri])
    flat = np.asarray(flat, np.int64)
    d = np.zeros(len(flat), np.int64)
    d[0] = flat[0]
    d[1:] = (flat[1:] - flat[:-1]) & 0xFFFF
    raw = d.astype("<u2").tobytes()
    return struct.pack("<I", len(raw)) + zlib.compress(raw, 9), len(flat)


def _find_mesh(spk, needle):
    n = needle.replace("/", "\\").lower()
    hits = [m for m in spk.meshes if m.path.replace("/", "\\").lower() == n
            or n in m.path.lower()]
    if not hits:
        raise SystemExit("target mesh not found: " + needle)
    return hits[0]


def _validate_output(path, target, expected):
    """Offline consistency check of the written SPK."""
    import ibuf
    s = spkmesh.Spk(path)
    mesh = _find_mesh(s, target)
    subs = s.subparts(mesh)
    mats = mesh_materials.read_materials(s)
    result = {"mesh": mesh.path, "subparts": len(subs), "checks": [], "errors": []}
    if len(subs) != len(expected):
        result["errors"].append("subpart count %d != expected %d" % (len(subs), len(expected)))
    for si, rec in enumerate(subs):
        mat = mesh_materials.for_subpart(mats, rec)
        off, size, cnt, typ = s.vbufs[rec[3]]
        g = geom.decode_vbuf(s.vstream[off:off + size], cnt, lzplus.shared())
        tri = ibuf.triangles(s, rec[2])
        bi = (g.get("raw_attrs") or {}).get(20)
        bw = (g.get("raw_attrs") or {}).get(16)
        remap_len = len(mat.get("remap") or []) if mat else 0
        row = {
            "subpart": si,
            "material": mat.get("name") if mat else None,
            "vertices": int(cnt),
            "triangles": int(len(tri)),
            "max_index": int(tri.max()) if len(tri) else -1,
            "remap_len": remap_len,
        }
        if expected[si]["vertices"] != int(cnt):
            result["errors"].append("subpart %d vertices %d != expected %d"
                                    % (si, cnt, expected[si]["vertices"]))
        if expected[si]["faces"] != len(tri):
            result["errors"].append("subpart %d triangles %d != expected %d"
                                    % (si, len(tri), expected[si]["faces"]))
        if len(tri) and int(tri.max()) >= int(cnt):
            result["errors"].append("subpart %d index out of range" % si)
        if bi is None or bw is None:
            result["errors"].append("subpart %d missing BlIdx/BlW" % si)
        else:
            if int(bi.max()) >= remap_len:
                result["errors"].append("subpart %d BlIdx %d >= remap %d"
                                        % (si, int(bi.max()), remap_len))
            sums = bw.astype(np.int64).sum(1)
            if len(sums) and (sums.min() != 255 or sums.max() != 255):
                result["errors"].append("subpart %d BlW sum range %d..%d"
                                        % (si, int(sums.min()), int(sums.max())))
            row["max_local_bone"] = int(bi.max())
        result["checks"].append(row)
    return result


def _target_skeleton_index(skel_pack, target_path):
    data = open(skel_pack, "rb").read()
    spk = spkmesh.Spk(data=data)
    path = target_path.replace("/", "\\").lower()
    for m in spk.meshes:
        if m.path.replace("/", "\\").lower() == path:
            return struct.unpack_from("<H", data, m.offset + 38)[0]
    return None


def import_rig(args):
    rig = json.load(open(args.rig, encoding="utf-8"))
    V = np.asarray(rig["mesh"]["vertices"], np.float64)
    N = np.asarray(rig["mesh"]["normals"], np.float64) if rig["mesh"].get("normals") else None
    UV = np.asarray(rig["mesh"]["uvs"], np.float64) if rig["mesh"].get("uvs") else None
    F = np.asarray(rig["mesh"]["faces"], np.int64)
    FM = np.asarray(rig["mesh"].get("face_material", []), np.int64)
    weights = rig.get("weights", [])
    rig_materials = rig.get("materials", [])

    if len(V) == 0 or len(F) == 0:
        raise SystemExit("rig has no geometry")
    if len(FM) != len(F):
        raise SystemExit("face_material length %d != faces %d" % (len(FM), len(F)))

    s = spkmesh.Spk(args.mesh_pack)
    mesh = _find_mesh(s, args.target)
    subs = s.subparts(mesh)
    mats = mesh_materials.read_materials(s)
    target_mats = [mesh_materials.for_subpart(mats, r) for r in subs]

    actual_sk = _target_skeleton_index(args.skeleton_all, mesh.path)
    declared_sk = rig.get("skeleton_index")
    if actual_sk is not None and declared_sk is not None and int(actual_sk) != int(declared_sk):
        if not args.allow_skeleton_mismatch:
            raise SystemExit("rig skeleton_index %s != target path sk_idx %s (use --allow-skeleton-mismatch)"
                             % (declared_sk, actual_sk))

    # Material order in the target must match the rig material list.
    target_names = [m["name"] if m else None for m in target_mats]
    rig_names = [m.get("name") for m in rig_materials]
    if len(target_names) != len(rig_names):
        raise SystemExit("target subparts %d != rig materials %d" % (len(target_names), len(rig_names)))
    # Use target material order, but report the mapping.
    material_face_index = {}
    for ti, tn in enumerate(target_names):
        candidates = [i for i, rn in enumerate(rig_names) if rn == tn]
        if not candidates:
            raise SystemExit("rig has no material named %r (target order %s, rig %s)"
                             % (tn, target_names, rig_names))
        material_face_index[ti] = candidates[0]
    if len(set(material_face_index.values())) != len(material_face_index):
        raise SystemExit("multiple target subparts map to one rig material")

    data = bytearray(open(args.mesh_pack, "rb").read())
    ihoff, ihsize, _ = s.sections["Index1DBufferHeaders"]
    iheaders = bytearray(data[ihoff:ihoff + ihsize])
    ioff, isize, _ = s.sections["Index1DBufferStreams"]
    istream = bytearray(data[ioff:ioff + isize])
    vhoff, vhsize, _ = s.sections["Vertex1DBufferHeaders"]
    vheaders = bytearray(data[vhoff:vhoff + vhsize])
    voff, vsize, _ = s.sections["Vertex1DBufferStreams"]
    vstream = bytearray(data[voff:voff + vsize])

    results = []
    bbox_lo = np.array([1e30, 1e30, 1e30])
    bbox_hi = np.array([-1e30, -1e30, -1e30])
    for si, rec in enumerate(subs):
        mat = target_mats[si]
        if mat is None or mat.get("remap") is None:
            raise SystemExit("target subpart %d has no SkinningRemapping" % si)
        remap = mat["remap"]
        mi = material_face_index[si]
        faces = F[FM == mi]
        used = sorted(set(int(v) for v in faces.ravel()))
        if not used:
            raise SystemExit("subpart %d has no faces for rig material %d" % (si, mi))
        # The T-34 rig and mesh are contiguous per material, but keep this general.
        used_arr = np.asarray(used, np.int64)
        lo = V[used_arr].min(0)
        hi = V[used_arr].max(0)
        bbox_lo = np.minimum(bbox_lo, lo)
        bbox_hi = np.maximum(bbox_hi, hi)
        local = {int(g): i for i, g in enumerate(used)}
        bw, bidx = _weights_payload(weights, used, remap)
        vblk = s.vstream[s.vbufs[rec[3]][0]:s.vbufs[rec[3]][0] + s.vbufs[rec[3]][1]]
        new_vbuf, vb_bbox = _build_vbuf(
            vblk, V[used_arr],
            N[used_arr] if N is not None else None,
            UV[used_arr] if UV is not None else None,
            bw, bidx)
        new_ibuf, nflat = _build_ibuf(faces, local)

        while len(istream) % 4:
            istream.append(0)
        i_new_off = len(istream)
        istream += new_ibuf
        struct.pack_into("<II", iheaders, rec[2] * 16, i_new_off, len(new_ibuf))
        struct.pack_into("<I", iheaders, rec[2] * 16 + 8, nflat)
        struct.pack_into("<I", iheaders, rec[2] * 16 + 12, s.ibufs[rec[2]][3])

        while len(vstream) % 4:
            vstream.append(0)
        v_new_off = len(vstream)
        vstream += new_vbuf
        struct.pack_into("<II", vheaders, rec[3] * 16, v_new_off, len(new_vbuf))
        struct.pack_into("<I", vheaders, rec[3] * 16 + 8, len(used))
        struct.pack_into("<I", vheaders, rec[3] * 16 + 12, s.vbufs[rec[3]][3])
        results.append({
            "subpart": si,
            "material": mat.get("name"),
            "faces": int(len(faces)),
            "vertices": int(len(used)),
            "vbuf": int(rec[3]),
            "ibuf": int(rec[2]),
        })

    out = pack_sections.rewrite(bytes(data), {
        "Index1DBufferHeaders": bytes(iheaders),
        "Index1DBufferStreams": bytes(istream),
        "Vertex1DBufferHeaders": bytes(vheaders),
        "Vertex1DBufferStreams": bytes(vstream),
    })
    out = bytearray(out)
    s2 = spkmesh.Spk(data=bytes(out))
    m2 = _find_mesh(s2, args.target)
    # Dictionary bbox = union of the new geometry; the card camera uses it.
    struct.pack_into("<6f", out, m2.offset + 8,
                     float(bbox_lo[0]), float(bbox_lo[1]), float(bbox_lo[2]),
                     float(bbox_hi[0]), float(bbox_hi[1]), float(bbox_hi[2]))
    os.makedirs(os.path.dirname(os.path.abspath(args.out_spk)), exist_ok=True)
    with open(args.out_spk, "wb") as fh:
        fh.write(out)

    validation = _validate_output(args.out_spk, args.target, results)
    if validation["errors"]:
        raise SystemExit("rig import validation failed:\n  " + "\n  ".join(validation["errors"]))

    info = {
        "rig": os.path.abspath(args.rig),
        "mesh_pack": os.path.abspath(args.mesh_pack),
        "target": mesh.path,
        "declared_skeleton_index": declared_sk,
        "actual_skeleton_index": actual_sk,
        "rig_vertices": int(len(V)),
        "rig_faces": int(len(F)),
        "subparts": results,
        "bbox": [float(x) for x in list(bbox_lo) + list(bbox_hi)],
        "out_spk": os.path.abspath(args.out_spk),
        "validation": validation,
    }
    if args.out_dat:
        subprocess.run([
            sys.executable, os.path.join(TOOLS, "dat_splice_multi.py"),
            args.base_dat, args.out_dat,
            args.mesh_entry, args.out_spk,
            args.skel_entry, args.skeleton_all,
            args.skel_us_entry, args.skeleton_us,
        ], check=True, cwd=ROOT)
        info["out_dat"] = os.path.abspath(args.out_dat)
    return info


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--rig", required=True)
    ap.add_argument("--mesh-pack", default=DEFAULT_MESH)
    ap.add_argument("--target", required=True)
    ap.add_argument("--skeleton-all", default=DEFAULT_SKEL_ALL)
    ap.add_argument("--skeleton-us", default=DEFAULT_SKEL_US)
    ap.add_argument("--out-spk", required=True)
    ap.add_argument("--out-dat", default=None)
    ap.add_argument("--base-dat", default=BASE_DAT)
    ap.add_argument("--mesh-entry", default=MESH_ENTRY)
    ap.add_argument("--skel-entry", default=SKEL_ENTRY)
    ap.add_argument("--skel-us-entry", default=SKEL_US_ENTRY)
    ap.add_argument("--allow-skeleton-mismatch", action="store_true")
    args = ap.parse_args(argv)
    info = import_rig(args)
    print(json.dumps(info, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
