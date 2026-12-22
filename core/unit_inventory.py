"""Build a unit -> model-path inventory from the layered NDF database.

The default layer is the pristine copy of:

    pc\\ndf\\patchable\\gfx\\everything.ndfbin

Usage:
    python core\\unit_inventory.py
    python core\\unit_inventory.py --layer exported\\_ndfL_131544.orig ^
      --out-dir exported\\unit_schema
    python core\\unit_inventory.py --unit Unit_2S15_Norov --json

Outputs:
    exported/unit_schema/unit_inventory.json
    exported/unit_schema/unit_inventory.csv

The unit list is every object carrying a ClassNameForDebug string, which includes
both real ground units (TUniteAuSolDescriptor, names usually Unit_*) and
company/building descriptors (TUniteDescriptor, names usually Company_/Building_).
The `class` field keeps them distinct.
"""
import argparse
import csv
import json
import os
import sys
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import edat
import ndf
import ndf_build
import ndf_edit
import ndf_container

INNER = "gfx\\everything.ndfbin"


def load_layer(path):
    c = edat.EdatContainer(path)
    e = [x for x in c.files
         if (x.path if hasattr(x, "path") else x.name).lower().endswith(INNER)][0]
    blob = c.read(e)
    c.close()
    cont = ndf_container.Container(blob)
    ed = ndf_edit.NdfEditor(blob)
    doc = ndf_build.parse(cont)
    return doc, ed


def value_text(doc, ed, val):
    t = val.type
    if t == 0x07:
        return doc.strings[val.value] if 0 <= val.value < len(doc.strings) else str(val.value)
    if t == 0x1C:
        return doc.strings[val.value] if 0 <= val.value < len(doc.strings) else str(val.value)
    if t == 0x08:
        raw = None
        try:
            n = getattr(val, "length", 0) or 0
            raw = bytes(doc.data[val.off:val.off + n]) if n else None
        except Exception:
            pass
        if raw is not None:
            return raw.decode("utf-16-le", "ignore").split("\x00")[0]
        if isinstance(val.value, bytes):
            return val.value.decode("utf-16-le", "ignore").split("\x00")[0]
        return str(val.value)
    if t == 0x1D:
        return val.value
    return val.value


def object_oid(val):
    v = val.value
    if isinstance(v, tuple):
        return v[0]
    return v


def unit_index(doc, ed):
    out = {}
    for o in doc.objects:
        for pid, val in o.props:
            if ed.pname.get(pid) == "ClassNameForDebug" and val.type == 0x07:
                name = doc.strings[val.value]
                out[name] = o.id
                break
    return out


def shallow_meta(doc, ed, o):
    meta = {}
    for pid, val in o.props:
        nm = ed.pname.get(pid, str(pid))
        if nm in ("DescriptorId", "Modules", "ProductionPrice", "MaxDeployableAmount",
                  "ShowInMenu", "UnitTypeTokens", "_ShortDatabaseName"):
            continue
        if val.type in (0x00, 0x01, 0x02, 0x03, 0x18, 0x19, 0x05, 0x06, 0x07, 0x1C, 0x1D):
            if val.type in (0x07, 0x1C):
                continue
            v = value_text(doc, ed, val)
            if isinstance(v, (int, float, bool, str)):
                meta[nm] = v
    return meta


def build_inventory(doc, ed):
    units = unit_index(doc, ed)
    n = len(doc.objects)
    # adjacency, one pass
    adj = [None] * n
    for o in doc.objects:
        refs = []
        seen = set()
        for _pid, val in o.props:
            stack = [val]
            while stack:
                cur = stack.pop()
                if cur.type == 0xBBBBBBBB:
                    t = object_oid(cur)
                    if 0 <= t < n and t not in seen:
                        seen.add(t)
                        refs.append(t)
                elif cur.type in (0x11, 0x12, 0x22) and cur.items:
                    for it in cur.items:
                        if isinstance(it, tuple):
                            stack.extend(it)
                        else:
                            stack.append(it)
        adj[o.id] = refs

    result = []
    for name, uid in sorted(units.items()):
        if not (0 <= uid < n):
            continue
        seen = {uid}
        order = [uid]
        i = 0
        while i < len(order):
            oid = order[i]
            i += 1
            for t in adj[oid]:
                if t not in seen:
                    seen.add(t)
                    order.append(t)
        models = []
        classes = Counter()
        for oid in order:
            o = doc.objects[oid]
            cn = ed.cname.get(o.class_id)
            classes[cn] += 1
            if cn != "TResourceMultiMaterialMesh":
                continue
            props = {ed.pname.get(pid, str(pid)): val for pid, val in o.props}
            fv = props.get("FileName")
            if fv is None:
                continue
            text = value_text(doc, ed, fv)
            if not isinstance(text, str) or not text.lower().endswith(".ase2ndfbin"):
                continue
            low = text.lower()
            if "_low" in low or "\\lods\\" in low:
                lod = "low"
            elif "_mid" in low:
                lod = "mid"
            else:
                lod = "high"
            um = props.get("UsefulnessMask")
            models.append({
                "path": text,
                "lod": lod,
                "usefulness_mask": value_text(doc, ed, um) if um is not None else None,
                "object_id": oid,
            })
        # de-duplicate paths, keep first order
        seen_paths = set()
        uniq = []
        for m in models:
            if m["path"] in seen_paths:
                continue
            seen_paths.add(m["path"])
            uniq.append(m)
        result.append({
            "name": name,
            "id": uid,
            "class": ed.cname.get(doc.objects[uid].class_id),
            "unit_graph_objects": len(order),
            "class_count": len(classes),
            "meta": shallow_meta(doc, ed, doc.objects[uid]),
            "models": uniq,
        })
    return result


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--layer", default=os.path.join(ROOT, "exported", "_ndfL_131544.orig"))
    ap.add_argument("--out-dir", default=os.path.join(ROOT, "exported", "unit_schema"))
    ap.add_argument("--unit", default=None, help="filter one unit name")
    ap.add_argument("--json", action="store_true", help="print one unit JSON and exit")
    args = ap.parse_args(argv)

    doc, ed = load_layer(args.layer)
    rows = build_inventory(doc, ed)
    if args.unit:
        hit = [r for r in rows if r["name"] == args.unit]
        if not hit:
            raise SystemExit("unit not found: %s" % args.unit)
        if args.json:
            print(json.dumps(hit[0], ensure_ascii=False, indent=2))
            return 0
        rows = hit
    os.makedirs(args.out_dir, exist_ok=True)
    out_json = os.path.join(args.out_dir, "unit_inventory.json")
    out_csv = os.path.join(args.out_dir, "unit_inventory.csv")
    with open(out_json, "w", encoding="utf-8", newline="\n") as fh:
        json.dump({"layer": args.layer, "unit_count": len(rows), "units": rows},
                  fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    with open(out_csv, "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["unit", "id", "class", "lod", "model_path", "usefulness_mask",
                    "graph_objects", "class_count"])
        for r in rows:
            if r["models"]:
                for m in r["models"]:
                    w.writerow([r["name"], r["id"], r["class"], m["lod"],
                                m["path"], m["usefulness_mask"], r["unit_graph_objects"],
                                r["class_count"]])
            else:
                w.writerow([r["name"], r["id"], r["class"], "", "", "",
                            r["unit_graph_objects"], r["class_count"]])
    classes = Counter(r["class"] for r in rows)
    print("layer:", args.layer)
    print("units:", len(rows))
    print("classes:", dict(classes))
    print("with models:", sum(1 for r in rows if r["models"]))
    print("wrote:", out_json)
    print("wrote:", out_csv)
    return 0


if __name__ == "__main__":
    sys.exit(main())
