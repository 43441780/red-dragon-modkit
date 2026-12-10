"""C7 full: re-encode EVERY stream of a mesh's vbuf with our own LZ+ encoders.

    python tools\\p3_c7_full.py <shipped-path> <source-mesh> <out.dat> [scale] [--sx= --sy= --sz= --shape= --size=]

Pipeline:
  1. decode every stream with the engine decoder emulator (works for all variants)
  2. author the position stream (scale/shape) and rebuild its symbol sequence
  3. re-encode each stream with c7_encode (u16 with N=16, u8 with N=8), same delta flags
  4. assemble a new vbuf: raw base + encoded SUBPs
  5. takeover + place (slot if it fits, otherwise reclaim space) + splice .dat
"""
import struct
import subprocess
import sys

import numpy as np

ROOT = r"D:\DeepSeek Harnees\WarGame Red Dragon"
sys.path.insert(0, ROOT + r"\tools")
import c7_decode
import c7_encode
import check_dict_tree
import dat_splice
import lzplus
import make_custom_vbuf_node as mc
import p3_slot_compact as P3
import spkmesh
import vbuf_fixed

PY = sys.executable
DONOR = "netz_mid.ase2ndfbin"


def run(args, label):
    p = subprocess.run([PY] + args, capture_output=True, text=True, cwd=ROOT)
    out = (p.stdout or "") + (p.stderr or "")
    if p.returncode != 0:
        raise SystemExit("%s failed:\n%s" % (label, out[-1500:]))
    return out


def build_full_encoded(vblob, n, scale, shape, size, sxyz):
    base_payload, subps = lzplus.split_vbuf_full(vblob)
    dec = lzplus.LzPlus()
    btag, bcnt = struct.unpack_from("<II", base_payload, 0)
    if btag & 0x800000:
        bases = bytes(base_payload[8:8 + bcnt])
    else:
        bases = bytes(dec.decode(base_payload, bcnt, 1))

    # ---- decode all streams (engine as oracle) ----
    streams = []
    for comp, flags, pl in subps:
        tag, cnt = struct.unpack_from("<II", pl, 0)
        raw = bool(tag & 0x800000)
        elem = 1 if comp == 4 else 2
        if raw:
            sym = list(pl[8:8 + cnt * elem])
        elif elem == 2:
            sym = list(struct.unpack("<%dH" % cnt, dec.decode(pl, cnt, 2)))
        else:
            sym = list(dec.decode(pl, cnt, 1))
        streams.append({"comp": comp, "flags": flags, "sym": sym, "orig_len": len(pl)})

    # ---- author positions ----
    ptag, pcount = struct.unpack_from("<II", subps[0][2], 0)
    if ptag == 0x00901401:
        parsed = vbuf_fixed.parse(subps[0][2])
        pos, _q = vbuf_fixed.positions(parsed, bases)
        mask = int(parsed["scale"])
    else:
        body = dec.decode(subps[0][2], pcount, 2)
        pos, scale_v, bbox, q = lzplus.decode_positions(body, bases, n)
        mask = int(scale_v)
    if shape:
        target = mc._shape_points(n, shape, size)
    else:
        c = (pos.min(axis=0) + pos.max(axis=0)) * 0.5
        target = c + (pos - c) * np.asarray(sxyz, dtype=np.float64)
    lo, hi = target.min(axis=0), target.max(axis=0)
    pad = np.maximum((hi - lo) * 0.02, 1e-3)
    bbox = np.concatenate([lo - pad, hi + pad])
    q = np.clip(np.round((target - bbox[:3]) / (bbox[3:] - bbox[:3]) * mask), 0, mask).astype(np.int64)
    tbl, _ = lzplus.decode_bases(bases, n)
    tbl = np.asarray(tbl, dtype=np.int64)
    deltas = np.zeros((n, 3), dtype=np.int64)
    deltas[0] = q[0]
    for j in range(1, n):
        deltas[j] = (q[j] - q[tbl[j]]) & mask
    fixed = vbuf_fixed.build(n, mask, bbox.tolist(), deltas)
    pos_sym = list(struct.unpack("<%dH" % ((len(fixed) - 8) // 2), fixed[8:]))
    if shape is None and abs(scale - 1.0) < 1e-12 and all(abs(v - 1.0) < 1e-12 for v in sxyz):
        # no authored change requested: keep the shipped position symbols (lossless re-encode)
        if ptag == 0x00901401:
            pos_sym = list(struct.unpack("<%dH" % ((len(subps[0][2]) - 8) // 2), subps[0][2][8:]))
        else:
            body_u16 = dec.decode(subps[0][2], pcount, 2)
            pos_sym = list(struct.unpack("<%dH" % pcount, body_u16))
    streams[0]["sym"] = pos_sym

    # ---- encode everything (base stream is self-encoded too) ----
    base_sym = list(bases)
    base_payload, base_stats = c7_encode.encode(base_sym, elem=1)
    base_back = list(dec.decode(base_payload, len(base_sym), 1))
    assert base_back == base_sym, "engine failed to decode re-encoded base stream"
    new_blob = bytearray(vblob[:16])
    struct.pack_into("<I", new_blob, 12, len(base_payload))
    new_blob += base_payload
    while len(new_blob) % 4:
        new_blob += b"\0"
    total = 0
    for i, (comp, flags, pl) in enumerate(subps):
        tag, cnt = struct.unpack_from("<II", pl, 0)
        elem = 1 if comp == 4 else 2
        sym = streams[i]["sym"]
        payload, stats = c7_encode.encode(sym, elem=elem)
        total += len(payload)
        # verify with the engine decoder
        raw_back = bytes(dec.decode(payload, len(sym), elem))
        back = (list(struct.unpack("<%dH" % len(sym), raw_back)) if elem == 2
                else list(raw_back))
        assert back == sym, "engine failed to decode re-encoded stream %d (comp=%d)" % (i, comp)
        idx = vblob.find(pl)
        hdr = bytearray(vblob[idx - 20:idx])
        struct.pack_into("<I", hdr, 16, len(payload))
        while len(new_blob) % 4:
            new_blob += b"\0"
        new_blob += hdr + payload
    while len(new_blob) % 4:
        new_blob += b"\0"
    return bytes(new_blob), total, len(vblob), None


def main():
    if len(sys.argv) < 4:
        print(__doc__)
        return 1
    shipped, source, out_dat = sys.argv[1], sys.argv[2], sys.argv[3]
    scale = 1.0
    sxyz = [1.0, 1.0, 1.0]
    shape = None
    size = 300.0
    for a in sys.argv[4:]:
        if a.startswith("--shape="):
            shape = a.split("=", 1)[1]
        elif a.startswith("--size="):
            size = float(a.split("=", 1)[1])
        elif a.startswith("--sx="):
            sxyz[0] = float(a.split("=", 1)[1])
        elif a.startswith("--sy="):
            sxyz[1] = float(a.split("=", 1)[1])
        elif a.startswith("--sz="):
            sxyz[2] = float(a.split("=", 1)[1])
        elif a.startswith("--"):
            pass
        else:
            scale = float(a)
            sxyz = [scale, scale, scale]

    pack = ROOT + r"\exported\_base_mesh.spk"
    blob = open(pack, "rb").read()
    S = spkmesh.Spk(data=blob)
    src_mesh = [m for m in S.meshes if source.lower() in m.path.lower()][0]
    rec = S.subparts(src_mesh)[0]
    vbuf = rec[3]
    off, vsize, count, typ = S.vbufs[vbuf]
    vblob = S.vstream[off:off + vsize]
    new_blob, encoded_total, orig_size, _ = build_full_encoded(vblob, count, scale, shape, size, sxyz)
    print("source %s verts=%d vbuf=%d: original %d B -> fully re-encoded %d B (payload %d B)"
          % (src_mesh.path, count, vbuf, orig_size, len(new_blob), encoded_total))
    if len(new_blob) > orig_size:
        print("  (larger than original: will use reclaimed free space)")

    tmp1 = ROOT + r"\exported\_cf1.spk"
    tmp2 = ROOT + r"\exported\_cf2.spk"
    tmp3 = ROOT + r"\exported\_cf3.spk"
    tmp4 = ROOT + r"\exported\_cf4.spk"
    m0 = [m for m in S.meshes if shipped.lower() in m.path.lower()][0]
    shipped_path = m0.path
    d, _, base = shipped_path.rpartition("\\")
    run([ROOT + r"\tools\rename_mesh_path.py", pack, tmp1, d + "\\", base, "zz_" + base[3:]], "rename")
    run([ROOT + r"\tools\dict_insert.py", tmp1, tmp2, "\\" + base, d, DONOR], "insert node")
    s2 = spkmesh.Spk(data=open(tmp2, "rb").read())
    new_idx = [i for i, m in enumerate(s2.meshes) if m.path == shipped_path][0]
    mm = s2.meshes[new_idx].multi_material_index
    run([ROOT + r"\tools\extend_gap_shared.py", tmp2, tmp3, str(new_idx), DONOR], "spatial")
    s3 = spkmesh.Spk(data=open(tmp3, "rb").read())
    blob3 = bytearray(open(tmp3, "rb").read())
    free = P3.unused_vbufs(bytes(blob3), s3)
    our_id = free[0][1]
    so, _ssz, _ = s3.sections["SingleMaterialMeshes"]
    mo, _msz, _ = s3.sections["MultiMaterialMeshes"]
    start, cnt = struct.unpack_from("<HH", blob3, mo + mm * 4)
    for k in range(cnt):
        off2 = so + (start + k) * 12
        struct.pack_into("<6H", blob3, off2,
                         struct.unpack_from("<H", blob3, off2)[0],
                         rec[1], rec[2], our_id, rec[4], rec[5])
    out_spk, our_id = P3.compact_streams(bytes(blob3), s3, len(new_blob), new_blob, count, typ)
    blob4 = bytearray(out_spk)
    for k in range(cnt):
        off2 = so + (start + k) * 12
        struct.pack_into("<H", blob4, off2 + 6, our_id)
    open(tmp4, "wb").write(bytes(blob4))
    check_dict_tree.check(tmp4)
    s4 = spkmesh.Spk(data=bytes(blob4))
    m4 = [m for m in s4.meshes if m.path == shipped_path][0]
    print("  new node records:", s4.subparts(m4))
    o, sz, c, t = s4.vbufs[our_id]
    print("  our vbuf: off=%d size=%d count=%d typ=0x%X" % (o, sz, c, t))
    sys.argv = ["dat_splice", ROOT + r"\exported\ZZ_1_131544.orig",
                r"pc\mesh\pack\gfxdescriptor\mesh_all.spk", tmp4, out_dat]
    dat_splice.main()
    print("done ->", out_dat)
    return 0


if __name__ == "__main__":
    sys.exit(main())
