"""Query the exported unit database (data/schema/units.csv).

    python core\\units.py stats
    python core\\units.py list --country RDA --category air --limit 15
    python core\\units.py list --role Tank --year-min 1980
    python core\\units.py show Unit_T34_85M
    python core\\units.py models --country RDA --lod high
    python core\\units.py weapons --ammo ATGM

Run core\\export_units.py first if units.csv is missing.
"""
import argparse
import csv
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UNITS = os.path.join(ROOT, "data", "schema", "units.csv")

COLUMNS = ["unit", "name_en", "country", "category_label", "role", "moving_label",
           "year", "price", "model_high"]


def load(path=UNITS):
    if not os.path.exists(path):
        raise SystemExit("missing %s — run: python core\\export_units.py" % path)
    return list(csv.DictReader(open(path, encoding="utf-8-sig")))


def match(row, value, fields):
    if not value:
        return True
    v = value.lower()
    return any(v in (row.get(f) or "").lower() for f in fields)


def filter_rows(rows, a):
    out = []
    for r in rows:
        if not match(r, a.country, ["country"]):
            continue
        if not match(r, a.category, ["category", "category_label"]):
            continue
        if not match(r, a.role, ["role", "role_value"]):
            continue
        if not match(r, a.moving, ["moving", "moving_label"]):
            continue
        if not match(r, a.text, ["unit", "name_en", "alias", "weapons", "ammo_types"]):
            continue
        if not match(r, getattr(a, "model", None),
                     ["model_high", "model_mid", "model_low", "model_secondary"]):
            continue
        if not match(r, getattr(a, "texture", None), ["textures"]):
            continue
        if not match(r, getattr(a, "transport", None), ["transportable", "transporter"]):
            continue
        if not match(r, getattr(a, "token", None), ["unit_type_tokens"]):
            continue
        if not match(r, getattr(a, "spec", None), ["specializations"]):
            continue
        if a.year_min and int(r["year"] or 0) < a.year_min:
            continue
        if a.year_max and int(r["year"] or 9999) > a.year_max:
            continue
        if a.weapon and not match(r, a.weapon, ["weapons", "ammo_types"]):
            continue
        out.append(r)
    return out


def print_table(rows, cols, limit=None):
    if not rows:
        return
    cols = [c for c in cols if any(c in r for r in rows[:1])] or cols
    widths = {}
    for c in cols:
        vals = [len(str(r.get(c) or "")) for r in rows] or [0]
        widths[c] = max([len(c)] + vals)
    print("  ".join(c.ljust(widths[c]) for c in cols))
    print("  ".join("-" * widths[c] for c in cols))
    for r in rows[:limit]:
        print("  ".join(str(r.get(c) or "").ljust(widths[c])[:widths[c]] for c in cols))


def cmd_stats(rows, a):
    import collections
    for field, label in (("country", "国家"), ("category_label", "分类"),
                         ("role", "职能"), ("moving_label", "移动")):
        c = collections.Counter(r.get(field) or "?" for r in rows)
        print("\n== %s ==" % label)
        for k, v in c.most_common(30):
            print("  %-28s %4d" % (k, v))
    print("\nunits:", len(rows))


def cmd_list(rows, a):
    sel = filter_rows(rows, a)
    if a.json:
        print(json.dumps(sel, ensure_ascii=False, indent=1))
        return
    print("%d unit(s)" % len(sel))
    print_table(sel, a.columns.split(",") if a.columns else COLUMNS, a.limit)


def cmd_show(rows, a):
    hit = [r for r in rows if r["unit"].lower() == a.unit.lower()]
    if not hit:
        hit = [r for r in rows if a.unit.lower() in r["unit"].lower()]
    if not hit:
        raise SystemExit("no unit matching %s" % a.unit)
    for r in hit[:3]:
        print("=" * 70)
        for k, v in r.items():
            if v:
                print("%-18s %s" % (k, v))


def cmd_models(rows, a):
    sel = filter_rows(rows, a)
    lod = a.lod or "high"
    col = "model_" + lod
    paths = sorted({r[col] for r in sel if r.get(col)})
    print("%d unit(s), %d unique %s model(s)" % (len(sel), len(paths), lod))
    for p in paths:
        print("  " + p)


def cmd_weapons(rows, a):
    sel = filter_rows(rows, a)
    import collections
    c = collections.Counter()
    for r in sel:
        for w in (r.get("weapons") or "").split("; "):
            if w:
                c[w.split("/")[-1]] += 1
    print("%d unit(s), %d weapon entries" % (len(sel), sum(c.values())))
    for k, v in c.most_common(40):
        print("  %-28s %4d" % (k, v))


def cmd_manifest(rows, a):
    sel = filter_rows(rows, a)
    payload = []
    for r in sel:
        payload.append({
            "unit": r["unit"],
            "country": r["country"],
            "name": r["name_en"],
            "models": {k: r["model_" + k] for k in ("high", "mid", "low", "secondary")
                       if r.get("model_" + k)},
            "textures": [t for t in (r.get("textures") or "").split("; ") if t],
            "transportable": [t for t in (r.get("transportable") or "").split("; ") if t],
            "transporter": [t for t in (r.get("transporter") or "").split("; ") if t],
            "weapons": r.get("weapons"),
        })
    if a.out:
        with open(a.out, "w", encoding="utf-8") as f:
            json.dump(payload, f, ensure_ascii=False, indent=1)
        print("wrote %s (%d units)" % (a.out, len(payload)))
    else:
        print(json.dumps(payload, ensure_ascii=False, indent=1))


def main():
    ap = argparse.ArgumentParser(description="query data/schema/units.csv")
    ap.add_argument("--csv", default=UNITS)
    sub = ap.add_subparsers(dest="cmd", required=True)

    def add_filters(p):
        p.add_argument("--country", default=None)
        p.add_argument("--category", default=None)
        p.add_argument("--role", default=None)
        p.add_argument("--moving", default=None)
        p.add_argument("--text", default=None)
        p.add_argument("--year-min", type=int, default=None)
        p.add_argument("--year-max", type=int, default=None)
        p.add_argument("--weapon", default=None)
        p.add_argument("--model", default=None)
        p.add_argument("--texture", default=None)
        p.add_argument("--transport", default=None)
        p.add_argument("--token", default=None)
        p.add_argument("--spec", default=None)

    p = sub.add_parser("stats"); add_filters(p)
    p = sub.add_parser("list"); add_filters(p)
    p.add_argument("--limit", type=int, default=30)
    p.add_argument("--columns", default=None)
    p.add_argument("--json", action="store_true")
    p = sub.add_parser("show"); p.add_argument("unit")
    p = sub.add_parser("models"); add_filters(p)
    p.add_argument("--lod", choices=["high", "mid", "low", "secondary"], default="high")
    p = sub.add_parser("weapons"); add_filters(p)
    p.add_argument("--ammo", default=None)
    p = sub.add_parser("textures"); add_filters(p)
    p.add_argument("--limit", type=int, default=40)
    p = sub.add_parser("manifest"); add_filters(p)
    p.add_argument("--out", default=None)

    a = ap.parse_args()
    rows = load(a.csv)
    if a.cmd == "stats":
        cmd_stats(rows, a)
    elif a.cmd == "list":
        cmd_list(rows, a)
    elif a.cmd == "show":
        cmd_show(rows, a)
    elif a.cmd == "models":
        cmd_models(rows, a)
    elif a.cmd == "weapons":
        if getattr(a, "ammo", None):
            a.weapon = a.ammo
        cmd_weapons(rows, a)
    elif a.cmd == "textures":
        sel = filter_rows(rows, a)
        paths = sorted({t for r in sel for t in (r.get("textures") or "").split("; ") if t})
        print("%d unit(s), %d unique texture(s)" % (len(sel), len(paths)))
        for p in paths[:a.limit]:
            print("  " + p)
    elif a.cmd == "manifest":
        cmd_manifest(rows, a)


if __name__ == "__main__":
    main()
