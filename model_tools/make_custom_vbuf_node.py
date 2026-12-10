"""P3: give a takeover node a BRAND-NEW raw vertex buffer (fully authored geometry).

Steps (structural edits first, stream append LAST - see docs/PLAN_C7_RETEST.md):
  1. build an all-raw vbuf for the donor mesh (positions fixed-format, optionally scaled);
  2. takeover chain: rename shipped node, insert new node under that path, spatial entry;
  3. point the new node's single-material record at the new vbuf id;
  4. append a new Vertex1DBufferHeaders entry + the blob to Vertex1DBufferStreams;
  5. splice a .dat.

    python tools\\make_custom_vbuf_node.py <shipped-path> <donor-mesh> <scale> <out.dat>
"""
import os
import struct
import subprocess
import sys

import numpy as np

ROOT = r"D:\DeepSeek Harnees\WarGame Red Dragon"
sys.path.insert(0, ROOT + r"\tools")
import check_dict_tree
import dat_splice
import lzplus
import pack_sections
import spkmesh
import vbuf_fixed

PY = sys.executable


def align4(n):
    return (n + 3) & ~3


def run(args, label):
    p = subprocess.run([PY] + args, capture_output=True, text=True, cwd=ROOT)
    out = (p.stdout or "") + (p.stderr or "")
    if p.returncode != 0:
        raise SystemExit("%s failed:\n%s" % (label, out[-1500:]))
    return out


def _shape_points(n, shape, size):
    import numpy as _np
    if shape == "spiky":
        pts = []
        for i in range(n):
            z = 1.0 - 2.0 * (i + 0.5) / n
            r = (1.0 - z * z) ** 0.5
            phi = i * 2.399963229728653
            rad = 1.0 if i % 2 else 2.2
            pts.append([r * _np.cos(phi) * rad, r * _np.sin(phi) * rad, z * rad])
        return _np.array(pts) * size
    if shape == "cube":
        pts = []
        for i in range(n):
            pts.append([(i % 2) * 2 - 1, ((i >> 1) & 1) * 2 - 1, ((i >> 2) & 1) * 2 - 1])
        return _np.array(pts) * size
    if shape == "plane":
        side = int(_np.ceil(_np.sqrt(n)))
        pts = []
        for i in range(n):
            pts.append([i % side, i // side, 0.0])
        return _np.array(pts) * size
    raise SystemExit("unknown shape " + shape)


def build_raw_vbuf(blob, needle, scale, conv_set=None, shape=None, size=300.0, drop=None, mixed=False):
    """Convert one mesh's vbuf to all-raw streams; position bbox scaled by `scale`."""
    s = spkmesh.Spk(data=blob)
    m = [x for x in s.meshes if needle.lower() in x.path.lower()][0]
    rec = s.subparts(m)[0]
    vbuf = rec[3]
    off, size, count, typ = s.vbufs[vbuf]
    vblob = s.vstream[off:off + size]
    base_payload, subps = lzplus.split_vbuf_full(vblob)
    dec = lzplus.LzPlus()
    _btag, bcount, *_ = lzplus.head(base_payload)
    bases = bytes(dec.decode(base_payload, bcount, 1))
    raw_base = struct.pack("<II", 0x00881401, len(bases)) + bases

    headers = []
    p = vblob.find(b"SUBP")
    while p >= 0 and p + 24 <= len(vblob):
        sz = int.from_bytes(vblob[p + 16:p + 20], "little")
        headers.append(bytes(vblob[p:p + 20]))
        p = vblob.find(b"SUBP", p + 20 + sz)

    n = count
    ptag, pcount, *_ = lzplus.head(subps[0][2])
    raw = dec.decode(subps[0][2], pcount, 2)
    mask = int.from_bytes(raw[0:2], "little") or 0x7FFF
    bbox = np.frombuffer(raw[2:26], dtype="<f4").astype(np.float64).copy()
    body = np.frombuffer(raw[28:28 + 6 * n], dtype="<u2").astype(np.int64).reshape(n, 3)
    flags0 = subps[0][1]
    tbl, _ = lzplus.decode_bases(bases, n)
    tbl = np.asarray(tbl, dtype=np.int64)
    q = body.copy()
    if flags0 & 2:
        for j in range(1, n):
            q[j] = (q[j] + q[tbl[j]]) & 0xFFFF
    if scale != 1.0:
        c = (bbox[:3] + bbox[3:]) * 0.5
        half = (bbox[3:] - bbox[:3]) * 0.5 * scale
        bbox = np.concatenate([c - half, c + half])
    # keep the stream's own field mask (netz uses 8191, units use 32767)
    mask2 = int(mask) if mask and (mask & (mask + 1)) == 0 else 0x7FFF
    if shape:
        pts = _shape_points(n, shape, size)
        bbox = np.concatenate([pts.min(axis=0), pts.max(axis=0)])
        pad = np.maximum((bbox[3:] - bbox[:3]) * 0.02, 1e-3)
        bbox = np.concatenate([bbox[:3] - pad, bbox[3:] + pad])
        q = np.clip(np.round((pts - bbox[:3]) / (bbox[3:] - bbox[:3]) * mask2), 0, mask2).astype(np.int64)
    deltas = np.zeros((n, 3), dtype=np.int64)
    deltas[0] = q[0]
    for j in range(1, n):
        deltas[j] = (q[j] - q[tbl[j]]) & mask2
    fixed = vbuf_fixed.build(n, mask2, bbox.tolist(), deltas)

    new_blob = bytearray(vblob[:16])
    struct.pack_into("<I", new_blob, 12, len(raw_base))
    new_blob += raw_base
    while len(new_blob) % 4:
        new_blob += b"\0"
    drop = drop or set()
    written = 0
    for i, (comp, flags, payload) in enumerate(subps):
        if i in drop:
            continue
        written += 1
        h = bytearray(headers[i])
        if i == 0:
            struct.pack_into("<I", h, 16, len(fixed))
            new_blob += h + fixed
        else:
            if conv_set is not None and i not in conv_set:
                new_blob += h + payload
                continue
            if mixed and not (flags & 2):
                # keep this stream entropy-coded (shipped form); safe as long as it is not
                # delta-coded, because only delta streams need the (now raw) base table
                new_blob += h + payload
                continue
            tag, cnt, *_ = lzplus.head(payload)
            elem = 1 if comp == 4 else 2
            sym = dec.decode(payload, cnt, elem)
            raw_payload = struct.pack("<II", tag | 0x00800000, cnt) + sym
            struct.pack_into("<I", h, 16, len(raw_payload))
            new_blob += h + raw_payload
    while len(new_blob) % 4:
        new_blob += b"\0"
    if drop:
        new_blob[9] = written
    return bytes(new_blob), vbuf, count, typ, m.path


def main():
    if len(sys.argv) < 5:
        print(__doc__)
        return 1
    shipped, donor, scale, out_dat = sys.argv[1], sys.argv[2], float(sys.argv[3]), sys.argv[4]
    pack = ROOT + r"\exported\_base_mesh.spk"

    blob = open(pack, "rb").read()
    if "--copy" in sys.argv:
        # isolation mode: append a VERBATIM copy of the donor's existing vbuf as a new buffer
        s0 = spkmesh.Spk(data=blob)
        m0 = [x for x in s0.meshes if donor.lower() in x.path.lower()][0]
        rec0 = s0.subparts(m0)[0]
        o0, sz0, c0, t0 = s0.vbufs[rec0[3]]
        raw_blob = bytes(s0.vstream[o0:o0 + sz0])
        donor_vbuf, donor_count, donor_typ, donor_path = rec0[3], 0, t0, m0.path
        donor_count = c0
    else:
        conv_set = None
        for a in sys.argv:
            if a.startswith("--convert="):
                conv_set = set(int(x) for x in a.split("=", 1)[1].split(",") if x != "")
        raw_blob, donor_vbuf, donor_count, donor_typ, donor_path = build_raw_vbuf(blob, donor, scale, conv_set)
    print("built all-raw vbuf for %s: %d bytes (was %d)"
          % (donor_path, len(raw_blob), len(blob)))

    tmp1 = ROOT + r"\exported\_cv1.spk"   # rename
    tmp2 = ROOT + r"\exported\_cv2.spk"   # insert node
    tmp3 = ROOT + r"\exported\_cv3.spk"   # spatial entry
    tmp4 = ROOT + r"\exported\_cv4.spk"   # new vbuf attached (append last)

    s = spkmesh.Spk(data=blob)
    m0 = [x for x in s.meshes if shipped.lower() in x.path.lower()][0]
    shipped_path = m0.path
    d, _, base = shipped_path.rpartition("\\")
    dummy = "zz_" + base[3:]

    run([ROOT + r"\tools\rename_mesh_path.py", pack, tmp1, d + "\\", base, dummy], "rename")
    s1 = spkmesh.Spk(data=open(tmp1, "rb").read())
    donor_name = donor_path.rsplit("\\", 1)[-1]
    run([ROOT + r"\tools\dict_insert.py", tmp1, tmp2, "\\" + base, d, donor_name], "insert node")
    s2 = spkmesh.Spk(data=open(tmp2, "rb").read())
    new_idx = [i for i, m in enumerate(s2.meshes) if m.path == shipped_path][0]
    new_mesh = s2.meshes[new_idx]
    mm = new_mesh.multi_material_index
    rec = s2.subparts(new_mesh)[0]
    don_rec = s.subparts([x for x in s.meshes if x.path == donor_path][0])[0]
    print("new node #%d mm=%d ; donor record %s" % (new_idx, mm, don_rec))
    run([ROOT + r"\tools\extend_gap_shared.py", tmp2, tmp3, str(new_idx), donor_name], "spatial")
    s3 = spkmesh.Spk(data=open(tmp3, "rb").read())

    # optional: zero the u32 field of the copied spatial records (hypothesis: it indexes subparts)
    blob3 = bytearray(open(tmp3, "rb").read())
    if "--zero-spatial" in sys.argv:
        so2, ss2, _ = s3.sections["SingleMaterialMeshes"]
        io2 = s3.sections["Index1DBufferHeaders"][0]
        gap = bytes(blob3[so2 + ss2:io2])
        entries = []
        k = 0
        while True:
            off = len(gap) - 12 - k * 12
            if off < 0:
                break
            a, c, ix = struct.unpack_from("<III", gap, off)
            if c == 0 or c > 400 or a > 4_000_000:
                break
            entries.append((a, c, ix))
            if ix == 0:
                break
            k += 1
        tstart = len(gap) - len(entries) * 12
        ent = {e[2]: e for e in entries}
        donor_idx = [i for i, m in enumerate(s3.meshes) if m.path == donor_path][0]
        e = ent.get(donor_idx)
        print("  spatial entry of donor: %s" % (e,))
        if e:
            st, cnt2, _ix = e
            for kk in range(cnt2):
                struct.pack_into("<I", blob3, so2 + ss2 + (st + kk) * 28 + 24, 0)
            print("  zeroed u32 of %d spatial records" % cnt2)

    so, ssz, scnt = s3.sections["SingleMaterialMeshes"]
    mo, msz, mcnt = s3.sections["MultiMaterialMeshes"]
    start, cnt = struct.unpack_from("<HH", blob3, mo + mm * 4)
    new_vbuf_id = len(s3.vbufs)
    keep_ref = "--keep-ref" in sys.argv
    _inp = None
    for a in sys.argv:
        if a.startswith("--inplace-id="):
            _inp = int(a.split("=", 1)[1])
    if _inp is not None:
        donor_vbuf = _inp
    _ov = None
    for a in sys.argv:
        if a.startswith("--reuse-id="):
            _ov = int(a.split("=", 1)[1])
    if _ov is not None:
        donor_vbuf = _ov
    reuse_early = ("--reuse-vbuf" in sys.argv) or (_ov is not None) or ("--inplace-id=" in "".join(sys.argv))
    target_vbuf = donor_vbuf if reuse_early else new_vbuf_id
    for k in range(cnt):
        # record layout: owner, material, ibuf, vbuf, unk, sk (six u16)
        off = so + (start + k) * 12
        struct.pack_into("<H", blob3, off + 4, don_rec[2])   # ibuf
        if not keep_ref:
            struct.pack_into("<H", blob3, off + 6, target_vbuf)  # vbuf
        print("  single[%d] ibuf=%d vbuf=%d%s" % (start + k, don_rec[2],
              new_vbuf_id, " (kept donor ref)" if keep_ref else ""))

    inplace_id = None
    for a in sys.argv:
        if a.startswith("--inplace-id="):
            inplace_id = int(a.split("=", 1)[1])
    if inplace_id is not None:
        # overwrite an existing vbuf area in place (no append, no new id)
        o_old, s_old, c_old, t_old = s3.vbufs[inplace_id]
        if len(raw_blob) > s_old:
            raise SystemExit("converted blob %d > slot %d" % (len(raw_blob), s_old))
        at = s3.sections["Vertex1DBufferStreams"][0] + o_old
        blob3[at:at + s_old] = b"\0" * s_old
        blob3[at:at + len(raw_blob)] = raw_blob
        h_off2, h_size2, _ = s3.sections["Vertex1DBufferHeaders"]
        struct.pack_into("<4I", blob3, h_off2 + inplace_id * 16,
                         o_old, len(raw_blob), donor_count, donor_typ)
        out_spk = bytes(blob3)
        open(tmp4, "wb").write(out_spk)
        print("in-place vbuf #%d: %d bytes into slot of %d (count=%d typ=0x%X)"
              % (inplace_id, len(raw_blob), s_old, donor_count, donor_typ))
        sys.argv = ["dat_splice", ROOT + r"\exported\ZZ_1_131544.orig",
                    r"pc\mesh\pack\gfxdescriptor\mesh_all.spk", tmp4, out_dat]
        dat_splice.main()
        print("done ->", out_dat)
        return 0

    # append the new vbuf header entry + stream data LAST
    h_off, h_size, _ = s3.sections["Vertex1DBufferHeaders"]
    headers = bytearray(blob3[h_off:h_off + h_size])
    v_off, v_size, _ = s3.sections["Vertex1DBufferStreams"]
    streams = bytearray(blob3[v_off:v_off + v_size])
    streams += b"\0" * (align4(len(streams)) - len(streams))
    pre_pad = 0
    for a in sys.argv:
        if a.startswith("--pre-pad="):
            pre_pad = int(a.split("=", 1)[1])
    if pre_pad:
        streams += b"\0" * pre_pad
    new_off = len(streams)
    streams += raw_blob
    while len(streams) % 4:
        streams += b"\0"
    reuse_override = None
    for a in sys.argv:
        if a.startswith("--reuse-id="):
            reuse_override = int(a.split("=", 1)[1])
    reuse = ("--reuse-vbuf" in sys.argv) or (reuse_override is not None)
    if reuse_override is not None:
        donor_vbuf = reuse_override
    if reuse:
        # repoint the donor's EXISTING vbuf id (no new id, no count change)
        struct.pack_into("<4I", headers, donor_vbuf * 16, new_off, len(raw_blob),
                         donor_count, donor_typ)
        new_vbuf_id = donor_vbuf
        print("  reusing existing vbuf #%d -> off=%d size=%d" % (donor_vbuf, new_off, len(raw_blob)))
    else:
        headers += struct.pack("<4I", new_off, len(raw_blob), donor_count, donor_typ)
    out_spk = pack_sections.rewrite(bytes(blob3),
                                    {"Vertex1DBufferHeaders": bytes(headers),
                                     "Vertex1DBufferStreams": bytes(streams)},
                                    counts={"Vertex1DBufferHeaders": len(s3.vbufs) + 1})
    # the pack header keeps its own copy of the vbuf count (+164) - the loader uses it
    out_spk = bytearray(out_spk)
    if not reuse:
        struct.pack_into("<I", out_spk, 164, len(s3.vbufs) + 1)
    out_spk = bytes(out_spk)
    open(tmp4, "wb").write(out_spk)
    print("appended vbuf #%d at stream offset %d (%d bytes)" % (new_vbuf_id, new_off, len(raw_blob)))

    # validate
    print("\n-- validation --")
    check_dict_tree.check(tmp4)
    s4 = spkmesh.Spk(data=out_spk)
    print("vbufs=%d (was %d) meshes=%d" % (len(s4.vbufs), len(s3.vbufs), len(s4.meshes)))
    m4 = [x for x in s4.meshes if x.path == shipped_path][0]
    r4 = s4.subparts(m4)[0]
    print("new node record now:", r4)
    o, sz, c, t = s4.vbufs[r4[3]]
    print("vbuf #%d -> off=%d size=%d count=%d typ=0x%X" % (r4[3], o, sz, c, t))

    sys.argv = ["dat_splice", ROOT + r"\exported\ZZ_1_131544.orig",
                r"pc\mesh\pack\gfxdescriptor\mesh_all.spk", tmp4, out_dat]
    dat_splice.main()
    print("done ->", out_dat)
    return 0


if __name__ == "__main__":
    sys.exit(main())
