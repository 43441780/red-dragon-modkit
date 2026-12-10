"""Unified v2 model import/export CLI for Wargame mesh packs.

Commands
--------
list       list mesh paths inside an SPK mesh pack
export-obj export one mesh (all subparts) to Wavefront OBJ
import-obj inject an OBJ into a target mesh path and optionally splice a .dat

This wrapper is intentionally thin: decoding is delegated to ``geom`` / ``lzplus``
and injection to ``bigmek_obj_inject.build_pack`` so the v2 CLI does not fork the
validated low-level implementation.

Examples
--------
python tools\\model_io_v2.py list --spk exported\\_newpath_build\\mesh_all.spk --filter m1_abram
python tools\\model_io_v2.py export-obj --spk exported\\_newpath_build\\mesh_all.spk \
    --filter m1_abramx --out-file exported\\model3d\\m1_export.obj
python tools\\model_io_v2.py import-obj --obj exported\\model3d\\selfmade_tank.obj \
    --mesh-pack exported\\_newpath_build\\mesh_all.spk --target m1_abramx \
    --out-spk exported\\_m1_selfmade_mesh.spk \
    --skeleton-all exported\\_m1_custom_skel_all_path.spk \
    --skeleton-us exported\\_m1_custom_skel_us_path.spk \
    --out-dat exported\\_m1_selfmade.dat
"""
import argparse
import json
import os
import re
import subprocess
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOLS = os.path.join(ROOT, "tools")
sys.path.insert(0, TOOLS)

import geom
import ibuf
import lzplus
import spkmesh
import bigmek_obj_inject as OI

DEFAULT_BASE_DAT = os.path.join(ROOT, "exported", "ZZ_1_131544.orig")
DEFAULT_SKEL_ALL = os.path.join(ROOT, "exported", "_skeleton_all.spk")
DEFAULT_SKEL_US = os.path.join(ROOT, "exported", "_skeleton_us.spk")
MESH_ENTRY = r"pc\mesh\pack\gfxdescriptor\mesh_all.spk"
SKEL_ENTRY = r"pc\mesh\pack\gfxdescriptor\skeleton_all.spk"
SKEL_US_ENTRY = r"pc\mesh\pack\gfxdescriptor\skeleton_us.spk"


def _safe_name(s):
    s = re.sub(r"[^A-Za-z0-9_.-]+", "_", s)
    return s.strip("_") or "mesh"


def _face_indices(spk, ib):
    # IBUFs are delta-encoded; ibuf.triangles() decodes them.  Do not use the
    # raw u16 words: they contain deltas and 0xFFFE/0xFFFF restart markers.
    return np.asarray(ibuf.triangles(spk, ib), dtype=np.int64)


def cmd_list(args):
    spk = spkmesh.Spk(args.spk)
    needle = (args.filter or "").lower()
    rows = [m.path for m in spk.meshes if not needle or needle in m.path.lower()]
    if args.json:
        print(json.dumps({"spk": args.spk, "count": len(rows), "meshes": rows},
                         ensure_ascii=False, indent=2))
    else:
        for p in rows:
            print(p)
        print("count", len(rows))
    return 0


def cmd_export_obj(args):
    spk = spkmesh.Spk(args.spk)
    needle = (args.filter or "").lower()
    candidates = [m for m in spk.meshes if not needle or needle in m.path.lower()]
    if not candidates:
        raise SystemExit("no mesh matched filter %r" % args.filter)
    if args.index is not None:
        if args.index < 0 or args.index >= len(candidates):
            raise SystemExit("--index out of range (0..%d)" % (len(candidates) - 1))
        candidates = [candidates[args.index]]
    mesh = candidates[0]
    out_file = args.out_file
    if not out_file:
        out_file = os.path.join(args.out_dir, _safe_name(mesh.path) + ".obj")
    os.makedirs(os.path.dirname(os.path.abspath(out_file)), exist_ok=True)

    sub_recs = spk.subparts(mesh)
    parts = []
    for si, rec in enumerate(sub_recs):
        ib, vb = rec[2], rec[3]
        off, size, count, typ = spk.vbufs[vb]
        blk = spk.vstream[off:off + size]
        g = geom.decode_vbuf(blk, count, lzplus.shared())
        pos = np.asarray(g["pos"], np.float64)
        nrm = g.get("nrm")
        uv = g.get("uv")
        tri = _face_indices(spk, ib)
        if tri.size and tri.max() >= len(pos):
            raise SystemExit("index out of range in subpart %d" % si)
        parts.append((pos, nrm, uv, tri))

    v_off = n_off = t_off = 1
    v_total = n_total = t_total = f_total = 0
    with open(out_file, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("# exported by model_io_v2.py\n")
        fh.write("# source: %s\n# mesh: %s\n" % (args.spk, mesh.path))
        for si, (pos, nrm, uv, tri) in enumerate(parts):
            name = _safe_name(mesh.name or "mesh") + "_part%d" % si
            fh.write("o %s\n" % name)
            for p in pos:
                fh.write("v %.6f %.6f %.6f\n" % tuple(float(x) for x in p))
            has_uv = uv is not None and len(uv) == len(pos)
            has_n = nrm is not None and len(nrm) == len(pos)
            if has_n:
                for n in nrm:
                    fh.write("vn %.6f %.6f %.6f\n" % tuple(float(x) for x in n))
            if has_uv:
                for t in uv:
                    fh.write("vt %.6f %.6f\n" % (float(t[0]), float(t[1])))
            for a, b, c in tri:
                if args.flip:
                    b, c = c, b
                ia = int(a) + v_off
                ib_ = int(b) + v_off
                ic = int(c) + v_off
                if has_uv and has_n:
                    ta, tb, tc = int(a) + t_off, int(b) + t_off, int(c) + t_off
                    na, nb, nc = int(a) + n_off, int(b) + n_off, int(c) + n_off
                    fh.write("f %d/%d/%d %d/%d/%d %d/%d/%d\n" %
                             (ia, ta, na, ib_, tb, nb, ic, tc, nc))
                elif has_uv:
                    ta, tb, tc = int(a) + t_off, int(b) + t_off, int(c) + t_off
                    fh.write("f %d/%d %d/%d %d/%d\n" % (ia, ta, ib_, tb, ic, tc))
                elif has_n:
                    na, nb, nc = int(a) + n_off, int(b) + n_off, int(c) + n_off
                    fh.write("f %d//%d %d//%d %d//%d\n" % (ia, na, ib_, nb, ic, nc))
                else:
                    fh.write("f %d %d %d\n" % (ia, ib_, ic))
                f_total += 1
            v_off += len(pos)
            if has_n:
                n_off += len(nrm)
            if has_uv:
                t_off += len(uv)
            v_total += len(pos)
            n_total += len(nrm) if has_n else 0
            t_total += len(uv) if has_uv else 0
    info = {
        "source": args.spk,
        "mesh": mesh.path,
        "out": os.path.abspath(out_file),
        "subparts": len(parts),
        "vertices": v_total,
        "triangles": f_total,
        "normals": n_total,
        "uvs": t_total,
    }
    if args.json:
        print(json.dumps(info, ensure_ascii=False, indent=2))
    else:
        print("exported", info["out"], "verts", v_total, "tris", f_total,
              "subparts", len(parts))
    return 0


def cmd_import_obj(args):
    out_spk, info = OI.build_pack(
        args.mesh_pack, args.target, args.obj, args.flip,
        args.subpart, args.keep_subparts, args.uv_center)
    if args.dry_run:
        print(json.dumps({"dry_run": True, **info}, ensure_ascii=False, indent=2))
        return 0
    os.makedirs(os.path.dirname(os.path.abspath(args.out_spk)), exist_ok=True)
    with open(args.out_spk, "wb") as fh:
        fh.write(out_spk)
    result = {"out_spk": os.path.abspath(args.out_spk), **info}
    if args.out_dat:
        cmd = [
            sys.executable, os.path.join(TOOLS, "dat_splice_multi.py"),
            args.base_dat, args.out_dat,
            args.mesh_entry, args.out_spk,
            args.skel_entry, args.skeleton_all,
            args.skel_us_entry, args.skeleton_us,
        ]
        subprocess.run(cmd, check=True, cwd=ROOT)
        result["out_dat"] = os.path.abspath(args.out_dat)
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print("imported", result["target"], "verts", result["vertices"],
              "tris", result["triangles"], "spk", result["out_spk"])
        if "out_dat" in result:
            print("dat", result["out_dat"])
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("list", help="list meshes")
    p.add_argument("--spk", required=True)
    p.add_argument("--filter", default=None)
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=cmd_list)

    p = sub.add_parser("export-obj", help="export one mesh to OBJ")
    p.add_argument("--spk", required=True)
    p.add_argument("--filter", default=None)
    p.add_argument("--index", type=int, default=None)
    p.add_argument("--out-file", default=None)
    p.add_argument("--out-dir", default=os.path.join(ROOT, "exported", "model3d"))
    p.add_argument("--flip", action="store_true")
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=cmd_export_obj)

    p = sub.add_parser("import-obj", help="inject an OBJ into a mesh path")
    p.add_argument("--obj", required=True)
    p.add_argument("--mesh-pack", required=True)
    p.add_argument("--target", required=True)
    p.add_argument("--out-spk", required=True)
    p.add_argument("--out-dat", default=None)
    p.add_argument("--base-dat", default=DEFAULT_BASE_DAT)
    p.add_argument("--skeleton-all", default=DEFAULT_SKEL_ALL)
    p.add_argument("--skeleton-us", default=DEFAULT_SKEL_US)
    p.add_argument("--mesh-entry", default=MESH_ENTRY)
    p.add_argument("--skel-entry", default=SKEL_ENTRY)
    p.add_argument("--skel-us-entry", default=SKEL_US_ENTRY)
    p.add_argument("--subpart", type=int, default=0)
    p.add_argument("--keep-subparts", action="store_true")
    p.add_argument("--uv-center", action="store_true")
    p.add_argument("--flip", action="store_true")
    p.add_argument("--dry-run", action="store_true")
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=cmd_import_obj)

    args = ap.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
