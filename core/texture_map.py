"""Build a mesh-folder -> texture list map from the texturegroup NDFs.

The game stores, for every model folder, a small `texobject_.ndfbin`:

    pc\\texturegroup\\assets\\3d\\units\\nk\\t-34\\texobject_.ndfbin
      TAutoTextureGroupObject
        FileDependencyList -> TFileDependencyList
          FileDependencies: [TFileDependency ...]
            ShortFileName  "Assets/3D/Units/NK/T-34/T-34.png"
            FileIdString   "Size=... MD5=..."

The folder name matches the mesh folder, which is how models and textures join.

    python core\\texture_map.py
    python core\\texture_map.py --dat "<game>\\Data\\WarGame\\PC\\48574\\ZZ_1.dat"

Writes data/schema/mesh_textures.json.
"""
import argparse
import collections
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import edat
import game_data
import ndf

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_DAT = os.environ.get("WARGAME_DAT") or ""
OUT = os.path.join(ROOT, "data", "schema", "mesh_textures.json")
TARGET = "texobject_.ndfbin"


def folder_of(path):
    """'pc\\texturegroup\\assets\\3d\\units\\nk\\t-34\\texobject_.ndfbin' -> 'assets\\3d\\units\\nk\\t-34'."""
    p = path.replace("/", "\\").lower()
    marker = "\\texturegroup\\"
    i = p.find(marker)
    if i < 0:
        return None
    return p[i + len(marker):].rsplit("\\", 1)[0]


def parse_texobject(blob):
    """Extract texture paths from one texobject ndfbin."""
    n = ndf.Ndf(blob)
    pname = {p.id: p.name for p in n.properties}
    out = []
    for o in n.objects:
        for pid, val in o.props:
            if pname.get(pid) != "ShortFileName":
                continue
            if val.type in (ndf.T_TABLESTRING, ndf.T_TABLESTRINGFILE):
                s = n.strings[val.value]
                if s.lower().endswith((".png", ".tgv", ".dds")):
                    out.append(s)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dat", default=None,
                    help="scan one .dat instead of the layered overlay")
    ap.add_argument("--out", default=OUT)
    args = ap.parse_args()

    if args.dat:
        if not os.path.exists(args.dat):
            raise SystemExit("dat not found: %s" % args.dat)
        c = edat.EdatContainer(args.dat)
        entries = [(f.path, (lambda f=f: c.read(f))) for f in c.files
                   if f.path.lower().endswith(TARGET)]
        closer = c.close
        source = args.dat
    else:
        g = game_data.GameData()
        entries = [(f.path, (lambda rel=rel, f=f: g.read(rel, f)))
                   for rel, f in g.files.values()
                   if f.path.lower().endswith(TARGET)]
        closer = lambda: None
        source = "overlay (%d layers)" % len(g.layers)

    print("source:", source)
    print("texobject files:", len(entries))

    mapping = {}
    stats = collections.Counter()
    for path, reader in entries:
        folder = folder_of(path)
        if not folder:
            stats["no_folder"] += 1
            continue
        try:
            textures = parse_texobject(reader())
        except Exception:
            stats["parse_error"] += 1
            continue
        if not textures:
            stats["empty"] += 1
            continue
        mapping.setdefault(folder, []).extend(textures)
        stats["ok"] += 1
    closer()

    # de-duplicate, keep order
    for k, v in mapping.items():
        seen = []
        for t in v:
            if t not in seen:
                seen.append(t)
        mapping[k] = seen

    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    json.dump(mapping, open(args.out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

    total_tex = sum(len(v) for v in mapping.values())
    exts = collections.Counter(t.rsplit(".", 1)[-1].lower() for v in mapping.values() for t in v)
    print("folders with textures:", len(mapping))
    print("texture entries:", total_tex, dict(exts))
    print("stats:", dict(stats))
    print("wrote", args.out)


if __name__ == "__main__":
    main()
