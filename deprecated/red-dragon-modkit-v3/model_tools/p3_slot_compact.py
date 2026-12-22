"""P3 large: build a big free region by dropping vbufs of NDF-unused meshes, then place a
fully converted (all-raw) vbuf there - without growing any section.

All edits keep section sizes identical (vertex stream stays the same byte length, header table
entry count unchanged), which is the only placement the loader accepts (see PLAN_C7_P3_C7.md).

    python tools\\p3_slot_compact.py <shipped-path> <source-mesh-substr> <out.dat> [scale] [--shape=X --size=N]
"""
import os
import struct
import subprocess
import sys

ROOT = r"D:\DeepSeek Harnees\WarGame Red Dragon"
sys.path.insert(0, ROOT + r"\tools")
import check_dict_tree
import dat_splice
import edat
import make_custom_vbuf_node as mc
import ndf_edit
import pack_sections
import spkmesh

PY = sys.executable
DONOR = "netz_mid.ase2ndfbin"
NDF = ROOT + r"\exported\NDF_Win_131544.orig"


def run(args, label):
    p = subprocess.run([PY] + args, capture_output=True, text=True, cwd=ROOT)
    out = (p.stdout or "") + (p.stderr or "")
    if p.returncode != 0:
        raise SystemExit("%s failed:\n%s" % (label, out[-1500:]))
    return out


def unused_vbufs(blob, s):
    c = edat.EdatContainer(NDF)
    e = [x for x in c.files if "everything.ndfbin" in x.path.lower()][0]
    ed = ndf_edit.NdfEditor(c.read(e, verify=True))
    strings = set(x.replace("\\", "/").lower() for x in ed.doc.strings)
    used = []
    for m in s.meshes:
        p = m.path.replace("\\", "/").lower()
        used.append((p in strings) or (("gamedata:/" + p) in strings))
    owner = {}
    for i, m in enumerate(s.meshes):
        if used[i]:
            continue
        try:
            for rec in s.subparts(m):
                owner.setdefault(rec[3], set()).add(i)
        except Exception:
            pass
    out = []
    for vid, ms in owner.items():
        if any(used[x] for x in ms):
            continue
        off, size, count, typ = s.vbufs[vid]
        out.append((size, vid, count, typ))
    out.sort(reverse=True)
    return out


def compact_streams(blob, s, need, conv_blob, conv_count, conv_typ):
    """Drop the largest unused vbuf slots until `need` bytes are free; repack in place."""
    free = unused_vbufs(blob, s)
    chosen = []
    acc = 0
    for size, vid, count, typ in free:
        chosen.append(vid)
        acc += size
        if acc >= need + 16:
            break
    if acc < need:
        raise SystemExit("not enough free space: %d < %d" % (acc, need))
    chosen_set = set(chosen)
    our_id = chosen[0]
    print("  dropping %d unused vbufs (%d bytes) -> our vbuf id = %d" % (len(chosen), acc, our_id))

    v_off, v_size, _ = s.sections["Vertex1DBufferStreams"]
    stream = blob[v_off:v_off + v_size]
    h_off, h_size, _ = s.sections["Vertex1DBufferHeaders"]
    headers = bytearray(blob[h_off:h_off + h_size])

    order = sorted(range(len(s.vbufs)), key=lambda i: s.vbufs[i][0])
    out = bytearray(v_size)
    cursor = 0
    new_off = {}
    for vid in order:
        o, sz, c, t = s.vbufs[vid]
        if vid in chosen_set:
            continue
        out[cursor:cursor + sz] = stream[o:o + sz]
        new_off[vid] = cursor
        cursor += (sz + 3) & ~3
    placed = cursor
    out[placed:placed + len(conv_blob)] = conv_blob
    if placed + len(conv_blob) > v_size:
        raise SystemExit("converted blob does not fit after compaction")
    print("  repacked: kept=%d placed=%d blob=%d section=%d" % (cursor, placed, len(conv_blob), v_size))

    for vid, no in new_off.items():
        o, sz, c, t = s.vbufs[vid]
        struct.pack_into("<4I", headers, vid * 16, no, sz, c, t)
    for vid in chosen:
        struct.pack_into("<4I", headers, vid * 16, placed, len(conv_blob), conv_count, conv_typ)
    return pack_sections.rewrite(blob, {"Vertex1DBufferStreams": bytes(out),
                                        "Vertex1DBufferHeaders": bytes(headers)}), our_id


def main():
    if len(sys.argv) < 4:
        print(__doc__)
        return 1
    shipped, source, out_dat = sys.argv[1], sys.argv[2], sys.argv[3]
    scale = 1.0
    shape = None
    size = 300.0
    for a in sys.argv[4:]:
        if a.startswith("--scale="):
            scale = float(a.split("=", 1)[1])
        elif a.startswith("--shape="):
            shape = a.split("=", 1)[1]
        elif a.startswith("--size="):
            size = float(a.split("=", 1)[1])
        elif a.startswith("--"):
            pass
        else:
            scale = float(a)

    pack = ROOT + r"\exported\_base_mesh.spk"
    blob = open(pack, "rb").read()
    S = spkmesh.Spk(data=blob)
    src_mesh = [m for m in S.meshes if source.lower() in m.path.lower()][0]
    src_rec = S.subparts(src_mesh)[0]
    drop = set()
    for a in sys.argv:
        if a.startswith("--drop="):
            drop = set(int(x) for x in a.split("=", 1)[1].split(",") if x != "")
    mixed = "--mixed" in sys.argv
    conv, _sv, conv_count, conv_typ, _sp = mc.build_raw_vbuf(blob, source, scale, None, shape, size, drop, mixed)
    print("source %s verts=%d -> converted %d bytes" % (src_mesh.path, conv_count, len(conv)))

    tmp1 = ROOT + r"\exported\_p3ma.spk"
    tmp2 = ROOT + r"\exported\_p3mb.spk"
    tmp3 = ROOT + r"\exported\_p3mc.spk"
    tmp4 = ROOT + r"\exported\_p3md.spk"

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
    free = unused_vbufs(bytes(blob3), s3)
    our_id = free[0][1]
    force_mat = None
    for a in sys.argv:
        if a.startswith("--material="):
            force_mat = int(a.split("=", 1)[1])
    so, _ssz, _ = s3.sections["SingleMaterialMeshes"]
    mo, _msz, _ = s3.sections["MultiMaterialMeshes"]
    start, cnt = struct.unpack_from("<HH", blob3, mo + mm * 4)
    for k in range(cnt):
        off = so + (start + k) * 12
        struct.pack_into("<6H", blob3, off,
                         struct.unpack_from("<H", blob3, off)[0],
                         force_mat if force_mat is not None else src_rec[1],
                         src_rec[2], our_id, src_rec[4], src_rec[5])

    out_spk, our_id = compact_streams(bytes(blob3), s3, len(conv), conv, conv_count, conv_typ)
    # point the records at the (unchanged) chosen id = our_id (first free slot)
    blob4 = bytearray(out_spk)
    for k in range(cnt):
        off = so + (start + k) * 12
        struct.pack_into("<H", blob4, off + 6, our_id)
    open(tmp4, "wb").write(bytes(blob4))
    print("  our vbuf id =", our_id)

    print("\n-- validation --")
    check_dict_tree.check(tmp4)
    s4 = spkmesh.Spk(data=bytes(blob4))
    m4 = [m for m in s4.meshes if m.path == shipped_path][0]
    print("new node records:", s4.subparts(m4))
    o, sz, c, t = s4.vbufs[our_id]
    print("our vbuf: off=%d size=%d count=%d typ=0x%X" % (o, sz, c, t))
    print("meshes=%d vbufs=%d" % (len(s4.meshes), len(s4.vbufs)))

    sys.argv = ["dat_splice", ROOT + r"\exported\ZZ_1_131544.orig",
                r"pc\mesh\pack\gfxdescriptor\mesh_all.spk", tmp4, out_dat]
    dat_splice.main()
    print("done ->", out_dat)
    return 0


if __name__ == "__main__":
    sys.exit(main())
