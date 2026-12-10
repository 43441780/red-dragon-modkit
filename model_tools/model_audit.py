"""Read-only model/skeleton audit for the active model toolchain.

Scans the active mesh pack, skeleton packs and rig JSON files, then writes a
machine-readable inventory and a short human summary. It never touches the game.

Usage:
    python tools\\model_audit.py
    python tools\\model_audit.py --out exported\\model_inventory.json --json-only
    python tools\\model_audit.py --check        # non-zero if error findings exist

What it checks:
  - mesh count and high/mid/low LOD split
  - subpart / material-slot distribution
  - skeleton path -> sk_idx -> block bone count/names
  - rig.json declared skeleton_index vs. the real path skeleton
  - rig bone names/order vs. skeleton block
  - rig vertex count vs. source mesh subpart vertex count
  - rig weights/material/face groups
"""
import argparse
import collections
import json
import os
import struct
import sys
from datetime import datetime, timedelta, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOLS = os.path.join(ROOT, "tools")
sys.path.insert(0, TOOLS)

import spkmesh
import skeleton_tree

MESH_PACK = os.path.join(ROOT, "exported", "_base_mesh.spk")
SKEL_ALL = os.path.join(ROOT, "exported", "_skeleton_all.spk")
SKEL_US = os.path.join(ROOT, "exported", "_skeleton_us.spk")
RIG_DIR = os.path.join(ROOT, "exported", "model3d")
OUT = os.path.join(ROOT, "exported", "model_inventory.json")

SEV_ERROR = "error"
SEV_WARN = "warn"
SEV_INFO = "info"


def _tz():
    return timezone(timedelta(hours=8))


def _now():
    return datetime.now(_tz()).isoformat(timespec="seconds")


def classify_lod(path):
    p = path.lower().replace("/", "\\")
    base = p.rsplit("\\", 1)[-1]
    if "\\lods\\" in p or base.endswith("_low.ase2ndfbin"):
        return "low"
    if "_mid" in p or base.endswith("_mid.ase2ndfbin"):
        return "mid"
    return "high"


def skel_table(data):
    toff, tsz, cnt = struct.unpack_from("<III", data, 176)
    return toff, tsz, cnt, toff + tsz


def read_skel_blocks(path):
    """Return {sk_idx: {bones, names, parents, size}} and path->sk_idx map."""
    data = open(path, "rb").read()
    spk = spkmesh.Spk(data=data)
    toff, tsz, cnt, base = skel_table(data)
    blocks = {}
    for i in range(cnt):
        off, size = struct.unpack_from("<II", data, toff + i * 8)
        seg = data[base + off:base + off + size]
        try:
            info = skeleton_tree.read_block(seg)
        except Exception:
            info = None
        if info:
            blocks[i] = {
                "bones": int(info["bones"]),
                "names": list(info["names"]),
                "parents": [int(x) for x in info.get("parents", [])],
                "size": int(size),
            }
    paths = {}
    for m in spk.meshes:
        try:
            idx = struct.unpack_from("<H", data, m.offset + 38)[0]
        except Exception:
            continue
        paths[m.path.lower()] = {"path": m.path, "sk_idx": int(idx)}
    return blocks, paths, len(spk.meshes), cnt


def mesh_inventory(path):
    spk = spkmesh.Spk(path)
    lod = collections.Counter()
    subs = collections.Counter()
    mats = collections.Counter()
    rows = []
    for m in spk.meshes:
        recs = spk.subparts(m)
        nsub = len(recs)
        lod_name = classify_lod(m.path)
        lod[lod_name] += 1
        subs[nsub] += 1
        mat_ids = sorted({int(r[1]) for r in recs})
        for mid in mat_ids:
            mats[mid] += 1
        rows.append({
            "path": m.path,
            "lod": lod_name,
            "subparts": nsub,
            "materials": mat_ids,
            "skeleton_index": int(m.skeleton_index),
        })
    return {
        "pack": os.path.abspath(path),
        "mesh_count": len(spk.meshes),
        "lod": dict(sorted(lod.items())),
        "subparts": {str(k): v for k, v in sorted(subs.items())},
        "material_refs": len(mats),
        "meshes": rows,
    }


def _norm_path(p):
    return p.replace("/", "\\").lower().strip("\\")


def _find_mesh(mesh_rows, source_model):
    needle = _norm_path(source_model)
    if needle in mesh_rows:
        return mesh_rows[needle]
    # allow rigs that store only a leaf / path suffix
    hits = [v for k, v in mesh_rows.items() if k.endswith(needle) or needle.endswith(k)]
    return hits[0] if hits else None


def _rig_vertex_count(mesh_row, spk):
    if not mesh_row:
        return None, None
    target = None
    for m in spk.meshes:
        if m.path == mesh_row["path"]:
            target = m
            break
    if target is None:
        return None, None
    counts = []
    for rec in spk.subparts(target):
        counts.append(int(spk.vbufs[rec[3]][2]))
    return sum(counts), counts


def audit_rigs(mesh_rows, skel_paths, skel_blocks, base_mesh, rig_dir, out):
    findings = []
    rigs = []
    if not os.path.isdir(rig_dir):
        return rigs, findings
    for base, _dirs, names in os.walk(rig_dir):
        for name in sorted(names):
            if name.lower() != "rig.json":
                continue
            p = os.path.join(base, name)
            try:
                rig = json.load(open(p, encoding="utf-8"))
            except Exception as exc:
                findings.append({"severity": SEV_ERROR, "file": os.path.relpath(p, ROOT),
                                 "message": "cannot parse rig.json: %s" % exc})
                continue
            source = rig.get("source_model", "")
            declared = rig.get("skeleton_index")
            key = _norm_path(source)
            actual_rec = skel_paths.get(key)
            if actual_rec is None:
                hits = [v for k, v in skel_paths.items() if k.endswith(key) or key.endswith(k)]
                actual_rec = hits[0] if hits else None
            actual_idx = actual_rec["sk_idx"] if actual_rec else None
            actual_block = skel_blocks.get(actual_idx) if actual_idx is not None else None
            declared_block = skel_blocks.get(int(declared)) if declared is not None else None
            rig_bones = [b.get("name") for b in rig.get("bones", [])]
            actual_names = actual_block["names"] if actual_block else []
            declared_names = declared_block["names"] if declared_block else []
            names_match = rig_bones == actual_names
            declared_match = rig_bones == declared_names
            mesh_row = _find_mesh(mesh_rows, source)
            rig_v = len(rig.get("mesh", {}).get("vertices", []) or [])
            rig_f = len(rig.get("mesh", {}).get("faces", []) or [])
            src_v, src_parts = _rig_vertex_count(mesh_row, base_mesh)
            weights = rig.get("weights", []) or []
            max_infl = max((len(w) for w in weights), default=0)
            materials = rig.get("materials", []) or []
            face_mats = rig.get("mesh", {}).get("face_material", []) or []
            face_mat_counts = collections.Counter(face_mats)
            entry = {
                "file": os.path.relpath(p, ROOT),
                "source_model": source,
                "declared_skeleton_index": declared,
                "actual_path_sk_idx": actual_idx,
                "rig_bones": len(rig_bones),
                "actual_bones": actual_block["bones"] if actual_block else None,
                "declared_block_bones": declared_block["bones"] if declared_block else None,
                "bone_names_match_actual": names_match,
                "bone_names_match_declared": declared_match,
                "rig_vertices": rig_v,
                "source_mesh_vertices": src_v,
                "source_subpart_vertices": src_parts,
                "rig_faces": rig_f,
                "materials": [{
                    "name": m.get("name"),
                    "slot": m.get("slot"),
                    "technique": m.get("technique"),
                    "texture": m.get("texture"),
                } for m in materials],
                "face_material_counts": {str(k): v for k, v in sorted(face_mat_counts.items())},
                "weighted_vertices": len(weights),
                "max_influences": max_infl,
            }
            if declared is not None and actual_idx is not None and int(declared) != int(actual_idx):
                findings.append({
                    "severity": SEV_ERROR,
                    "file": entry["file"],
                    "message": "declared skeleton_index %s != actual path sk_idx %s"
                               % (declared, actual_idx),
                    "suggested_skeleton_index": actual_idx,
                })
            if actual_block is None:
                findings.append({"severity": SEV_ERROR, "file": entry["file"],
                                 "message": "actual skeleton block not found"})
            elif not names_match:
                missing = [n for n in rig_bones if n not in actual_names]
                extra = [n for n in actual_names if n not in rig_bones]
                findings.append({
                    "severity": SEV_ERROR,
                    "file": entry["file"],
                    "message": "rig bone names/order != actual skeleton block",
                    "missing_in_actual": missing[:12],
                    "extra_in_actual": extra[:12],
                })
            if declared_block is None and declared is not None:
                findings.append({"severity": SEV_WARN, "file": entry["file"],
                                 "message": "declared skeleton block %s not found" % declared})
            if src_v is not None and src_v != rig_v:
                findings.append({
                    "severity": SEV_WARN,
                    "file": entry["file"],
                    "message": "rig vertices %d != source mesh vertices %d" % (rig_v, src_v),
                })
            if src_v is not None and src_v == rig_v:
                findings.append({
                    "severity": SEV_INFO,
                    "file": entry["file"],
                    "message": "rig vertices match source mesh (%d)" % src_v,
                })
            if len(materials) != len(face_mat_counts):
                findings.append({
                    "severity": SEV_WARN,
                    "file": entry["file"],
                    "message": "rig materials %d != face material groups %d"
                               % (len(materials), len(face_mat_counts)),
                })
            rigs.append(entry)
    return rigs, findings


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--mesh-pack", default=MESH_PACK)
    ap.add_argument("--skeleton-all", default=SKEL_ALL)
    ap.add_argument("--skeleton-us", default=SKEL_US)
    ap.add_argument("--rig-dir", default=RIG_DIR)
    ap.add_argument("--out", default=OUT)
    ap.add_argument("--json-only", action="store_true")
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args(argv)

    missing = [p for p in (args.mesh_pack, args.skeleton_all) if not os.path.exists(p)]
    if missing:
        raise SystemExit("missing required packs:\n" + "\n".join(missing))

    base = spkmesh.Spk(args.mesh_pack)
    mesh_info = mesh_inventory(args.mesh_pack)
    mesh_rows = {_norm_path(r["path"]): r for r in mesh_info["meshes"]}

    skel_blocks, skel_paths, skel_path_count, block_count = read_skel_blocks(args.skeleton_all)
    us_blocks, us_paths, us_path_count, us_block_count = read_skel_blocks(args.skeleton_us) \
        if os.path.exists(args.skeleton_us) else ({}, {}, 0, 0)

    rigs, findings = audit_rigs(mesh_rows, skel_paths, skel_blocks, base, args.rig_dir, args.out)
    for f in findings:
        if f["severity"] == SEV_INFO:
            continue
        # echo important findings in the console
        print("[%s] %s: %s" % (f["severity"].upper(), f["file"], f["message"]))

    lod = mesh_info["lod"]
    if "high" not in lod:
        findings.append({"severity": SEV_ERROR, "file": args.mesh_pack,
                         "message": "no high LOD meshes found"})
    report = {
        "schema": 1,
        "generated_at": _now(),
        "active_assets": {
            "mesh_pack": os.path.abspath(args.mesh_pack),
            "skeleton_all": os.path.abspath(args.skeleton_all),
            "skeleton_us": os.path.abspath(args.skeleton_us) if os.path.exists(args.skeleton_us) else None,
        },
        "mesh": {
            "count": mesh_info["mesh_count"],
            "lod": lod,
            "subparts": mesh_info["subparts"],
            "material_refs": mesh_info["material_refs"],
        },
        "skeleton": {
            "all": {"path_nodes": skel_path_count, "blocks": block_count},
            "us": {"path_nodes": us_path_count, "blocks": us_block_count} if us_path_count else None,
        },
        "rigs": rigs,
        "findings": findings,
        "hint": "rig skeleton_index must resolve through the model path; do not trust a stale rig index",
    }
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(report, fh, ensure_ascii=False, indent=2)
        fh.write("\n")

    if not args.json_only:
        print("mesh : %d  lod=%s" % (mesh_info["mesh_count"], lod))
        print("skel : paths=%d blocks=%d (us: %d/%d)" % (
            skel_path_count, block_count, us_path_count, us_block_count))
        print("rigs : %d" % len(rigs))
        for r in rigs:
            print("  %s" % r["file"])
            print("    source            : %s" % r["source_model"])
            print("    declared sk_idx   : %s" % r["declared_skeleton_index"])
            print("    actual path sk_idx: %s" % r["actual_path_sk_idx"])
            print("    bones             : rig=%s actual=%s match=%s" % (
                r["rig_bones"], r["actual_bones"], r["bone_names_match_actual"]))
            print("    vertices          : rig=%s source=%s" % (
                r["rig_vertices"], r["source_mesh_vertices"]))
            print("    materials         : %d, subparts faces=%s" % (
                len(r["materials"]), r["face_material_counts"]))
        errs = [f for f in findings if f["severity"] == SEV_ERROR]
        warns = [f for f in findings if f["severity"] == SEV_WARN]
        print("findings: %d error, %d warn" % (len(errs), len(warns)))
        print("out:", os.path.abspath(args.out))

    if args.check and any(f["severity"] == SEV_ERROR for f in findings):
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
