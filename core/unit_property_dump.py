"""Full-property dump for a unit's complete NDF object graph.

Usage:
    python core\\unit_property_dump.py --unit Unit_T80 --out exported\\bigmek\\schema\\Unit_T80.json
    python core\\unit_property_dump.py --unit Unit_M1A1HA_Abrams_US --out ...
    python core\\unit_property_dump.py --all-units --out exported\\bigmek\\schema\\units_index.json

The output contains every reachable object (unit + module descriptors + depiction +
resources + ammunition + selectors), every property with its NDF type and value, and
the reference path that leads to it.  This is the baseline for "full property" cloning
and for the unit editor schema.
"""
import argparse
import glob
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import edat
import ndf
import ndf_container
import ndf_build
import ndf_edit
import deep_clone as DC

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
    return doc, ed, blob


def unit_index(doc, ed):
    out = {}
    for o in doc.objects:
        for pid, v in o.props:
            if ed.pname.get(pid) == "ClassNameForDebug" and v.type == 0x07:
                out[doc.strings[v.value]] = o.id
    return out


def wide_string(doc, ed, val):
    raw = None
    n = getattr(val, "length", None) or 0
    try:
        raw = bytes(doc.data[val.off:val.off + n]) if n else None
    except Exception:
        raw = None
    if raw is None and isinstance(val.value, bytes):
        raw = val.value
    if raw is None and isinstance(val.value, str):
        return val.value
    if raw is not None:
        try:
            return raw.decode("utf-16-le", "ignore").split("\x00")[0]
        except Exception:
            return raw.hex()
    return None


def walk_refs(val, path, out):
    """Collect (path, Value) for every object-reference inside a value tree."""
    t = val.type
    if t == 0xBBBBBBBB:
        out.append((path, val))
        return
    if t == 0x11:
        for i, it in enumerate(val.items or []):
            walk_refs(it, "%s[%d]" % (path, i), out)
        return
    if t == 0x12:
        for i, it in enumerate(val.items or []):
            try:
                k, v = it
            except Exception:
                continue
            walk_refs(k, "%s[%d].key" % (path, i), out)
            walk_refs(v, "%s[%d].value" % (path, i), out)
        return
    if t == 0x22:
        items = val.items or []
        if isinstance(items, tuple) and len(items) == 2:
            walk_refs(items[0], path + ".key", out)
            walk_refs(items[1], path + ".value", out)
        else:
            for i, it in enumerate(items):
                walk_refs(it, "%s[%d]" % (path, i), out)


def summarize(doc, ed, val, max_depth, depth=0):
    t = val.type
    tname = ndf.TYPE_NAMES.get(t, hex(t))
    if t == 0xBBBBBBBB:
        oid = DC._oid(val)
        cls = ed.cname.get(doc.objects[oid].class_id) if 0 <= oid < len(doc.objects) else "?"
        return {"kind": "ref", "ref": oid, "class": cls}
    if t == 0x07:
        return {"kind": "string", "text": doc.strings[val.value]}
    if t == 0x1C:
        return {"kind": "string_ref", "index": val.value,
                "text": doc.strings[val.value] if 0 <= val.value < len(doc.strings) else "?"}
    if t == 0x08:
        return {"kind": "wide_string", "text": wide_string(doc, ed, val)}
    if t == 0x1A:
        try:
            return {"kind": "descriptor_id", "hex": bytes(doc.data[val.off:val.off + 16]).hex()}
        except Exception:
            return {"kind": "descriptor_id", "value": str(val.value)}
    if t == 0x1D:
        return {"kind": "loc_hash", "value": val.value}
    if t in (0x11, 0x12, 0x22):
        if depth >= max_depth:
            n = len(val.items or [])
            return {"kind": tname, "items": n, "truncated": True}
        if t == 0x12:
            out = []
            for it in (val.items or []):
                try:
                    k, v = it
                except Exception:
                    continue
                out.append({"key": summarize(doc, ed, k, max_depth, depth + 1),
                            "value": summarize(doc, ed, v, max_depth, depth + 1)})
            return {"kind": "map_list", "items": out}
        if t == 0x22:
            items = val.items or []
            if isinstance(items, tuple) and len(items) == 2:
                return {"kind": "map",
                        "key": summarize(doc, ed, items[0], max_depth, depth + 1),
                        "value": summarize(doc, ed, items[1], max_depth, depth + 1)}
            return {"kind": "map", "items": [summarize(doc, ed, it, max_depth, depth + 1)
                                             for it in items]}
        return {"kind": tname, "items": [summarize(doc, ed, it, max_depth, depth + 1)
                                         for it in (val.items or [])]}
    v = val.value
    if isinstance(v, bytes):
        v = v.hex()
    elif isinstance(v, (tuple, list)):
        v = list(v)
    return {"kind": tname, "value": v}


def dump_unit(doc, ed, unit_name, max_depth=3):
    units = unit_index(doc, ed)
    if unit_name not in units:
        raise SystemExit("unit not found: %s" % unit_name)
    start = units[unit_name]
    seen = {start: "Unit"}
    order = [start]
    i = 0
    while i < len(order):
        oid = order[i]
        i += 1
        path = seen[oid]
        for pid, val in doc.objects[oid].props:
            pname = ed.pname.get(pid, str(pid))
            refs = []
            walk_refs(val, "%s.%s" % (path, pname), refs)
            for rpath, rval in refs:
                tgt = DC._oid(rval)
                if 0 <= tgt < len(doc.objects) and tgt not in seen:
                    seen[tgt] = rpath
                    order.append(tgt)
    objs = []
    for oid in order:
        o = doc.objects[oid]
        props = []
        for pid, val in o.props:
            props.append({
                "name": ed.pname.get(pid, str(pid)),
                "type": ndf.TYPE_NAMES.get(val.type, hex(val.type)),
                "value": summarize(doc, ed, val, max_depth),
            })
        objs.append({"id": oid, "class": ed.cname.get(o.class_id), "path": seen[oid],
                     "props": props})
    classes = {}
    for o in objs:
        classes[o["class"]] = classes.get(o["class"], 0) + 1
    return {"unit": unit_name, "unit_id": start, "objects": len(objs),
            "classes": classes, "graph": objs}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--unit", default="Unit_T80")
    ap.add_argument("--all-units", action="store_true")
    ap.add_argument("--layer", default=os.path.join(ROOT, "exported", "_ndfL_131544.orig"))
    ap.add_argument("--out", default="")
    ap.add_argument("--depth", type=int, default=3, help="nested list/map summary depth")
    args = ap.parse_args()

    doc, ed, _blob = load_layer(args.layer)
    units = unit_index(doc, ed)
    if args.all_units:
        out = {"layer": args.layer, "unit_count": len(units),
               "units": sorted(units.keys())}
        path = args.out or os.path.join(ROOT, "exported", "bigmek", "schema", "units_index.json")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            json.dump(out, fh, ensure_ascii=False, indent=2)
            fh.write("\n")
        print("units:", len(units), "->", path)
        return 0

    data = dump_unit(doc, ed, args.unit, max_depth=args.depth)
    path = args.out or os.path.join(ROOT, "exported", "bigmek", "schema",
                                    "%s_full.json" % args.unit)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(data, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    print("unit:", args.unit, "objects:", data["objects"],
          "classes:", len(data["classes"]), "->", path)
    for cls, n in sorted(data["classes"].items()):
        print("  %-42s %d" % (cls, n))
    return 0


if __name__ == "__main__":
    sys.exit(main())
