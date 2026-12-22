"""Scan every unit in the pristine NDF layer and aggregate the complete property schema.

Usage:
    python core\\unit_property_scan_all.py [--layer ...] [--outdir ...]

Outputs:
    all_units_property_stats.json - per-unit graph sizes, class usage, global summary
    class_schema_all.json         - every class: all property names + NDF types + usage

The scanner builds the object reference adjacency once, so per-unit BFS over ~4800 units
is cheap.  No game files are modified.
"""
import argparse
import glob
import json
import os
import statistics
import sys
import time
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import edat
import ndf
import ndf_container
import ndf_build
import ndf_edit
import deep_clone as DC
import unit_property_dump as UPD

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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--layer", default=os.path.join(ROOT, "exported", "_ndfL_131544.orig"))
    ap.add_argument("--outdir", default=os.path.join(ROOT, "exported", "bigmek", "schema"))
    args = ap.parse_args()
    os.makedirs(args.outdir, exist_ok=True)

    t0 = time.time()
    doc, ed = load_layer(args.layer)
    n_objects = len(doc.objects)
    units = UPD.unit_index(doc, ed)
    print("objects:", n_objects, "units:", len(units), "strings:", len(doc.strings), flush=True)

    # 1) adjacency: object id -> referenced object ids (deduped, insertion order)
    print("building reference adjacency ...", flush=True)
    adj = [None] * n_objects
    for o in doc.objects:
        out = []
        seen = set()
        for _pid, val in o.props:
            refs = []
            UPD.walk_refs(val, "", refs)
            for _p, rv in refs:
                t = DC._oid(rv)
                if 0 <= t < n_objects and t not in seen:
                    seen.add(t)
                    out.append(t)
        adj[o.id] = out
    n_edges = sum(len(x) for x in adj)
    print("adjacency ready: %d edges (%.1fs)" % (n_edges, time.time() - t0), flush=True)

    # 2) global class schema (all objects, not only unit graphs)
    class_props = defaultdict(lambda: defaultdict(lambda: {"types": set(), "count": 0}))
    class_objects = Counter()
    for o in doc.objects:
        cls = ed.cname.get(o.class_id)
        class_objects[cls] += 1
        class_props[cls]  # ensure classes whose objects have no properties are kept
        for pid, val in o.props:
            pname = ed.pname.get(pid, str(pid))
            rec = class_props[cls][pname]
            rec["types"].add(ndf.TYPE_NAMES.get(val.type, hex(val.type)))
            rec["count"] += 1

    # 3) per-unit graph BFS
    print("scanning %d unit graphs ..." % len(units), flush=True)
    unit_rows = []
    class_usage = Counter()          # class -> number of units whose graph contains it
    class_obj_usage = Counter()      # class -> total object occurrences across unit graphs
    unit_prop_names = set()
    t1 = time.time()
    for idx, (name, uid) in enumerate(sorted(units.items())):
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
        classes = Counter()
        for oid in order:
            cls = ed.cname.get(doc.objects[oid].class_id)
            classes[cls] += 1
            class_obj_usage[cls] += 1
            for pid, val in doc.objects[oid].props:
                unit_prop_names.add(ed.pname.get(pid, str(pid)))
        for cls in classes:
            class_usage[cls] += 1
        unit_rows.append({"unit": name, "id": uid, "objects": len(order),
                          "classes": len(classes)})
        if (idx + 1) % 500 == 0:
            print("  scanned %d/%d (%.1fs)" % (idx + 1, len(units), time.time() - t1), flush=True)
    print("unit scan done in %.1fs" % (time.time() - t1), flush=True)

    sizes = [r["objects"] for r in unit_rows]
    cls_counts = [r["classes"] for r in unit_rows]
    sizes_sorted = sorted(sizes)
    summary = {
        "layer": args.layer,
        "objects_total": n_objects,
        "units_total": len(units),
        "edges_total": n_edges,
        "unit_graph_objects": {
            "min": min(sizes), "max": max(sizes),
            "mean": round(statistics.mean(sizes), 1),
            "median": statistics.median(sizes),
            "p90": sizes_sorted[int(len(sizes_sorted) * 0.9)],
        },
        "unit_graph_classes": {
            "min": min(cls_counts), "max": max(cls_counts),
            "mean": round(statistics.mean(cls_counts), 1),
            "median": statistics.median(cls_counts),
        },
        "classes_in_unit_graphs": len(class_usage),
        "classes_global": len(class_objects),
        "property_names_used_by_units": len(unit_prop_names),
        "top10_largest_units": sorted(unit_rows, key=lambda r: -r["objects"])[:10],
        "unit_classes": dict(class_usage.most_common()),
    }
    schema_all = {
        "layer": args.layer,
        "class_count": len(class_props),
        "classes": {
            cls: {
                "objects": class_objects[cls],
                "property_count": len(props),
                "properties": {
                    pname: {"types": sorted(rec["types"]), "occurrences": rec["count"]}
                    for pname, rec in sorted(props.items())
                },
            }
            for cls, props in sorted(class_props.items())
        },
    }
    stats_path = os.path.join(args.outdir, "all_units_property_stats.json")
    schema_path = os.path.join(args.outdir, "class_schema_all.json")
    with open(stats_path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump({"summary": summary, "units": unit_rows}, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    with open(schema_path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(schema_all, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    print("done in %.1fs" % (time.time() - t0))
    print("stats:", stats_path)
    print("schema:", schema_path)
    print("classes in unit graphs:", len(class_usage), "/ global:", len(class_objects))
    print("property names used by unit graphs:", len(unit_prop_names))
    print("graph objects: min=%d median=%s max=%d" %
          (min(sizes), statistics.median(sizes), max(sizes)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
