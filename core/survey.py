"""Survey the live game install: depot chain, .dat inventory, effective overlay.

Two views are printed:

1. physical  — every depot directory and its `.dat` files (what is on disk);
2. effective — the overlay the engine sees (newest inner path wins).

    python core\\survey.py
    python core\\survey.py --json data\\reports\\game_layers.json
"""
import argparse
import collections
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import edat
import game_data

DEFAULT_GAME = game_data.DEFAULT_GAME
KEY_FILES = [
    r"pc\ndf\patchable\gfx\everything.ndfbin",
    r"pc\mesh\pack\gfxdescriptor\mesh_all.spk",
    r"pc\mesh\pack\gfxdescriptor\skeleton_all.spk",
    r"pc\mesh\pack\gfxdescriptor\skeleton_us.spk",
    r"pc\texture\*.tgv",
]


def human(n):
    n = float(n)
    return "%.1f GB" % (n / 1024 ** 3) if n >= 1024 ** 3 else "%.1f MB" % (n / 1024 ** 2)


def physical(pc):
    depots = []
    for base, _dirs, files in os.walk(pc):
        if not any(f.lower().endswith(".dat") for f in files):
            continue
        depots.append(os.path.relpath(base, pc))
    depots.sort(key=game_data._numeric_key)

    layers = []
    for depot in depots:
        dats = []
        ext = collections.Counter()
        total = entries = 0
        for name in sorted(os.listdir(os.path.join(pc, depot))):
            if not name.lower().endswith(".dat"):
                continue
            p = os.path.join(pc, depot, name)
            row = {"name": name, "bytes": os.path.getsize(p), "entries": 0, "ext": {}}
            try:
                c = edat.EdatContainer(p)
                row["entries"] = len(c.files)
                row["ext"] = dict(collections.Counter(
                    f.path.rsplit(".", 1)[-1].lower() for f in c.files if "." in f.path))
                ext.update(row["ext"])
                c.close()
            except Exception as exc:
                row["error"] = str(exc)
            total += row["bytes"]
            entries += row["entries"]
            dats.append(row)
        layers.append({"depot": depot.replace("\\", "/"), "dats": dats,
                       "bytes": total, "entries": entries, "ext": dict(ext)})
        print("%-18s %3d .dat  %9s  %7d entries  %s" % (
            depot.replace("\\", "/") or ".", len(dats), human(total), entries,
            ", ".join("%s:%d" % kv for kv in ext.most_common(4))))
    return layers


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--game", default=os.environ.get("WARGAME_DIR") or DEFAULT_GAME)
    ap.add_argument("--json")
    args = ap.parse_args()
    pc = os.path.join(args.game, "Data", "WarGame", "PC")
    if not os.path.isdir(pc):
        raise SystemExit("not a WarGame install: %s" % pc)

    print("== physical layers ==")
    layers = physical(pc)
    total_bytes = sum(l["bytes"] for l in layers)
    print("\ntotal: %d depot dirs, %d .dat, %s, %d entries" % (
        len(layers), sum(len(l["dats"]) for l in layers), human(total_bytes),
        sum(l["entries"] for l in layers)))

    print("\n== effective overlay ==")
    g = game_data.GameData(args.game)
    ext = collections.Counter()
    size = collections.Counter()
    for rel, f in g.files.values():
        e = f.path.rsplit(".", 1)[-1].lower() if "." in f.path else ""
        ext[e] += 1
        size[e] += f.size
    print("inner paths: %d   logical bytes: %s" % (len(g.files), human(sum(size.values()))))
    for e, n in ext.most_common(14):
        print("   %-10s %6d files  %10s" % (e or "-", n, human(size[e])))

    print("\nkey file -> winning layer:")
    precedence = {}
    for key in KEY_FILES:
        if "*" in key:
            continue
        rel, f = g.files.get(key.lower(), (None, None))
        precedence[key] = rel
        print("   %-52s <- %s  (%d B)" % (key, rel, f.size if f else 0))

    if args.json:
        os.makedirs(os.path.dirname(os.path.abspath(args.json)), exist_ok=True)
        json.dump({"game": args.game, "layers": layers, "total_bytes": total_bytes,
                   "overlay_paths": len(g.files), "overlay_ext": dict(ext.most_common()),
                   "precedence": precedence, "effective_layers": g.layers},
                  open(args.json, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print("\nwrote", args.json)


if __name__ == "__main__":
    main()
