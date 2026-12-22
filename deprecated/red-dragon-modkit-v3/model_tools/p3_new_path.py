"""Add a model at a BRAND-NEW path (no takeover): new dict leaf + five record types + spatial remap.

    python tools\\p3_new_path.py <anchor-dir> <new-leaf-name> <donor-substr> <out.dat> [--blob=copy|selfencode]

The anchor directory must already exist in the pack dictionary (e.g. assets\\3d\\units\\us\\m35_cargo).
Nothing is renamed; the old nodes keep their paths and data. To make the engine use the new path,
also point an NDF model-path string at it (tools\\point_unit_at_mesh.py).
"""
import struct
import subprocess
import sys

ROOT = r"D:\DeepSeek Harnees\WarGame Red Dragon"
sys.path.insert(0, ROOT + r"\tools")
import copy_mesh_v8 as V
import dat_splice
import dict_insert as DI
import extend_gap_shared as EG
import pack_sections
import p3_c7_full as ENC
import spkmesh

import os
BASE = os.environ.get("BIGMEK_BASE_MESH") or (ROOT + r"\exported\_base_mesh.spk")
MM_REC = 4
SINGLE_REC = 12
HDR_REC = 16
HDR_MESH = (0x30, 0x3C, 0x78)
HDR_SINGLE = 0x84
HDR_IBUF = 0x90
HDR_VBUF = 0xA4


def gap_remap(data, S, leaves, leaf_final, new_leaf, donor_leaf_idx, new_mesh_idx):
    so, ss, _ = S.sections["SingleMaterialMeshes"]
    io = S.sections["Index1DBufferHeaders"][0]
    g0, gl = so + ss, io - (so + ss)
    records, _table, entries = EG.parse_gap(data[g0:io])
    new_of = {id(n): i for i, n in enumerate(leaf_final)}
    remap = [new_of[id(n)] for n in leaves]
    donor_entry = next(e for e in entries if e[2] == donor_leaf_idx)
    table_final = [(a, c, remap[idx]) for (a, c, idx) in entries]
    table_final.append((donor_entry[0], donor_entry[1], new_mesh_idx))
    table_final.sort(key=lambda e: e[2])
    if len({e[2] for e in table_final}) != len(table_final):
        raise SystemExit("duplicate mesh index in spatial table")
    add = b"".join(struct.pack("<III", a, c, idx) for (a, c, idx) in table_final)
    new_gap = records + add
    delta = len(new_gap) - gl
    out = bytearray(data[:g0]) + bytearray(new_gap) + bytearray(data[g0 + gl:])
    at = g0 + gl
    pos = 52
    for nm in spkmesh.NAMES:
        o = struct.unpack_from("<I", out, pos)[0]
        if o >= at:
            struct.pack_into("<I", out, pos, o + delta)
        pos += 8
        if nm not in ("Index1DBufferStreams", "Vertex1DBufferStreams"):
            pos += 4
    for foff in (36, 40):
        v = struct.unpack_from("<I", out, foff)[0]
        if v >= at:
            struct.pack_into("<I", out, foff, v + delta)
    V.shift_header(out, at, delta)
    struct.pack_into("<I", out, 216, len(table_final))
    struct.pack_into("<I", out, 212, len(table_final) * EG.ENT)
    struct.pack_into("<I", out, 12, len(out))
    return bytes(out)


def main():
    if len(sys.argv) < 5:
        print(__doc__)
        return 2
    anchor_path, new_name, donor_sub, out_dat = sys.argv[1:5]
    blob_mode = "copy"
    for a in sys.argv[5:]:
        if a.startswith("--blob="):
            blob_mode = a.split("=", 1)[1]

    data, S, order, root = DI.load(BASE)

    def fullpath(n):
        parts = []
        while n is not None:
            parts.append(n.name)
            n = n.parent
        return "".join(reversed(parts))

    leaves = [n for n in order if not n.is_dir]
    if "\\" in donor_sub or "/" in donor_sub:
        needle = donor_sub.lower().replace("/", "\\")
        donor = next(n for n in leaves if needle in fullpath(n).lower())
    else:
        donor = next(n for n in leaves if donor_sub.lower() in n.name.lower())
    d_mm, d_sk = struct.unpack_from("<HH", donor.raw, 36)
    bbox = struct.unpack_from("<6f", donor.raw, 8)
    flags = struct.unpack_from("<I", donor.raw, 32)[0]
    mo, _, mcnt = S.sections["MultiMaterialMeshes"]
    so, _, scnt = S.sections["SingleMaterialMeshes"]
    mm_start, mm_count = struct.unpack_from("<HH", data, mo + d_mm * MM_REC)
    donor_leaf_idx = leaves.index(donor)

    anchor = None
    want = anchor_path.lower().replace("/", "\\").rstrip("\\")
    for n in order:
        if n.is_dir and fullpath(n).lower().rstrip("\\").endswith(want):
            anchor = n
            break
    if anchor is None:
        raise SystemExit("anchor directory not found: %r" % anchor_path)
    print("anchor %r, donor %r, new leaf %r" % (fullpath(anchor), donor.name, new_name))

    lname = "\\" + new_name          # leaf names carry their leading separator
    nl = DI.N()
    nl.start = nl.group = nl.entry_size = 0
    nl.raw = DI.make_leaf(lname, mcnt, d_sk, bbox, flags)
    nl.name, nl.is_dir, nl.children, nl.parent = lname, False, [], anchor
    anchor.children.append(nl)
    new_path = fullpath(nl)
    print("new model path:", new_path)

    new_order = []

    def dfs(n):
        new_order.append(n)
        for c in n.children:
            dfs(c)

    dfs(root)
    leaf_final = [n for n in new_order if not n.is_dir]
    DI.layout(new_order)
    dict_blob = b"".join(n.raw for n in new_order)
    new_mesh_idx = leaf_final.index(nl)
    print("new mesh index:", new_mesh_idx)

    data1 = gap_remap(data, S, leaves, leaf_final, nl, donor_leaf_idx, new_mesh_idx)
    S1 = spkmesh.Spk(data=data1)

    mo1, msz1, _ = S1.sections["MultiMaterialMeshes"]
    so1, ssz1, _ = S1.sections["SingleMaterialMeshes"]
    multi = bytearray(data1[mo1:mo1 + msz1]) + struct.pack("<HH", scnt, mm_count)
    single = bytearray(data1[so1:so1 + ssz1])
    donor_recs = [data1[so1 + (mm_start + k) * SINGLE_REC:so1 + (mm_start + k + 1) * SINGLE_REC]
                  for k in range(mm_count)]
    uniq_ib = sorted({struct.unpack_from("<6H", r)[2] for r in donor_recs})
    uniq_vb = sorted({struct.unpack_from("<6H", r)[3] for r in donor_recs})
    for r in donor_recs:
        rec = bytearray(r)
        struct.pack_into("<H", rec, 0, mcnt)
        single += rec

    ho, hsz, hc = S1.sections["Index1DBufferHeaders"]
    iso, iss, _ = S1.sections["Index1DBufferStreams"]
    vho, vhsz, vhc = S1.sections["Vertex1DBufferHeaders"]
    vso, vss, _ = S1.sections["Vertex1DBufferStreams"]
    ih = bytearray(data1[ho:ho + hsz])
    istream = bytearray(data1[iso:iso + iss])
    vh = bytearray(data1[vho:vho + vhsz])
    vstream = bytearray(data1[vso:vso + vss])
    imap, vmap = {}, {}
    for i, old in enumerate(uniq_ib):
        o, s, c, t = struct.unpack_from("<4I", data1, ho + old * HDR_REC)
        istream += data1[iso + o:iso + o + s]
        ih += struct.pack("<4I", len(istream) - s, s, c, t)
        imap[old] = hc + i
    for i, old in enumerate(uniq_vb):
        o, s, c, t = struct.unpack_from("<4I", data1, vho + old * HDR_REC)
        blob = bytes(data1[vso + o:vso + o + s])
        if blob_mode == "selfencode":
            blob = ENC.build_full_encoded(blob, c, 1.0, None, 300.0, [1.0, 1.0, 1.0])[0]
            blob = blob + b"\0" * ((4 - len(blob) % 4) % 4)
        new_off = len(vstream)
        vstream += blob
        while len(vstream) % 4:
            vstream += b"\0"
        vh += struct.pack("<4I", new_off, len(blob), c, t)
        vmap[old] = vhc + i

    out = bytearray(pack_sections.rewrite(data1, {
        "Dictionary": dict_blob,
        "MultiMaterialMeshes": bytes(multi),
        "SingleMaterialMeshes": bytes(single),
        "Index1DBufferHeaders": bytes(ih),
        "Index1DBufferStreams": bytes(istream),
        "Vertex1DBufferHeaders": bytes(vh),
        "Vertex1DBufferStreams": bytes(vstream),
    }, counts={
        "Dictionary": len(leaf_final),
        "MultiMaterialMeshes": mcnt + 1,
        "SingleMaterialMeshes": scnt + mm_count,
        "Index1DBufferHeaders": hc + len(uniq_ib),
        "Vertex1DBufferHeaders": vhc + len(uniq_vb),
    }))

    S2 = spkmesh.Spk(data=bytes(out))
    so2, _, _ = S2.sections["SingleMaterialMeshes"]
    for k in range(mm_count):
        at = so2 + (scnt + k) * SINGLE_REC
        r = list(struct.unpack_from("<6H", out, at))
        r[2] = imap[r[2]]
        r[3] = vmap[r[3]]
        struct.pack_into("<6H", out, at, *r)
    for off in HDR_MESH:
        struct.pack_into("<I", out, off, len(leaf_final))
    struct.pack_into("<I", out, HDR_SINGLE, scnt + mm_count)
    struct.pack_into("<I", out, HDR_IBUF, hc + len(uniq_ib))
    struct.pack_into("<I", out, HDR_VBUF, vhc + len(uniq_vb))
    struct.pack_into("<I", out, 12, len(out))

    tmp = ROOT + r"\exported\_newpath.spk"
    open(tmp, "wb").write(bytes(out))
    chk = subprocess.run([sys.executable, ROOT + r"\tools\check_pack_invariants.py", tmp],
                         capture_output=True, text=True, cwd=ROOT)
    print((chk.stdout or "").strip())
    if chk.returncode != 0:
        raise SystemExit("invariants failed")

    sys.argv = ["dat_splice", ROOT + r"\exported\ZZ_1_131544.orig",
                r"pc\mesh\pack\gfxdescriptor\mesh_all.spk", tmp, out_dat]
    dat_splice.main()
    print("done ->", out_dat)
    print("NDF target string: GameData:/" + new_path.lstrip("\\").replace("\\", "/"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
