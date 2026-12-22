"""Cross-check every model path exported by export_units.py against the mesh pack.

The unit database says a unit uses `GameData:/Assets/3D/Units/.../X.Ase2NdfBin`.
This tool verifies that path really exists in mesh_all.spk (normalized to the
pack's inner namespace `assets\\3d\\...`), for high / mid / low / secondary.

    python core\\check_model_paths.py
    python core\\check_model_paths.py --check     # exit 1 when a path is missing

Writes data/reports/model_path_check.json.
"""
import argparse
import csv
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import spkmesh

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UNITS = os.path.join(ROOT, "data", "schema", "units.csv")
MESH = os.path.join(ROOT, "data", "packs", "_base_mesh.spk")
OUT = os.path.join(ROOT, "data", "reports", "model_path_check.json")


def normalize(path):
    """'GameData:/Assets/3D/Units/FR/X/Y.Ase2NdfBin' -> 'assets\\3d\\units\\fr\\x\\y.ase2ndfbin'."""
    p = path.strip()
    for prefix in ("GameData:/", "CommonData:/", "ZZ:/"):
        if p.lower().startswith(prefix.lower()):
            p = p[len(prefix):]
            break
    p = p.replace("/", "\\").lower()
    if p.startswith("assets\\"):
        return p
    return p


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--units", default=UNITS)
    ap.add_argument("--mesh", default=MESH)
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    spk = spkmesh.Spk(args.mesh)
    names = {m.path.replace("/", "\\").lower() for m in spk.meshes}
    print("mesh pack nodes:", len(names))

    rows = list(csv.DictReader(open(args.units, encoding="utf-8-sig")))
    print("unit rows:", len(rows))

    stats = {}
    missing = []
    for col in ("model_high", "model_mid", "model_low", "model_secondary"):
        ok = bad = empty = 0
        for r in rows:
            raw = (r.get(col) or "").strip()
            if not raw or raw.lower().endswith("rien.ase2ndfbin"):
                empty += 1
                continue
            if normalize(raw) in names:
                ok += 1
            else:
                bad += 1
                if len(missing) < 200:
                    missing.append({"unit": r["unit"], "column": col, "path": raw})
        stats[col] = {"ok": ok, "missing": bad, "empty": empty}

    for col, s in stats.items():
        print("%-16s ok=%-5d missing=%-4d empty=%d" % (col, s["ok"], s["missing"], s["empty"]))

    result = {"mesh_nodes": len(names), "units": len(rows), "stats": stats,
              "missing_samples": missing}
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    json.dump(result, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("wrote", OUT)

    total_missing = sum(s["missing"] for s in stats.values())
    if args.check and total_missing:
        print("CHECK FAILED: %d missing path(s)" % total_missing)
        return 1
    print("CHECK OK" if not total_missing else "note: %d missing" % total_missing)
    return 0


if __name__ == "__main__":
    sys.exit(main())
