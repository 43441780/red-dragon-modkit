"""Show the internal directory structure of a game package.

Two package kinds, one view:

  .dat  (edat)  its dictionary is a real prefix tree -> `pc\\mesh\\pack\\...`
  .spk  (MESH)  a flat mesh dictionary whose names are asset paths
                -> `assets\\3d\\units\\urss\\t-80u\\t-80u.ase2ndfbin`

    python core\\packtree.py dat data\\orig\\ZZ_1_131544.orig
    python core\\packtree.py dat data\\orig\\ZZ_1_131544.orig --depth 4 --files pc\\mesh
    python core\\packtree.py spk data\\packs\\_base_mesh.spk --depth 4
    python core\\packtree.py install --json data\\reports\\pack_trees.json

Every directory shows its recursive file count and byte total.
"""
import argparse
import collections
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import edat
import spkmesh

RELATED = (".ndfbin", ".spk", ".tgv", ".ppk", ".dic", ".ess", ".kdt", ".scenario")


def human(n):
    n = float(n)
    for unit in ("B", "KB", "MB", "GB"):
        if n < 1024 or unit == "GB":
            return "%.1f %s" % (n, unit) if unit != "B" else "%d B" % n
        n /= 1024


def new_node():
    return {"files": 0, "bytes": 0, "children": {}}


def add(node, parts, size):
    node["files"] += 1
    node["bytes"] += size
    if not parts:
        return
    child = node["children"].get(parts[0])
    if child is None:
        child = node["children"][parts[0]] = new_node()
    add(child, parts[1:], size)


def build(items):
    root = new_node()
    for path, size in items:
        parts = [p for p in path.replace("/", "\\").split("\\") if p]
        add(root, parts, size)
    return root


def show(root, maxdepth, out=None):
    """Print the tree, one line per directory with recursive totals."""
    sink = out or print

    def walk(node, prefix, name, last, depth):
        conn = "" if depth == 0 else ("`- " if last else "|- ")
        sink("%s%s%s  (%d files, %s)" % (prefix, conn, name, node["files"],
                                         human(node["bytes"])))
        if depth >= maxdepth:
            return
        kids = sorted(node["children"].items(), key=lambda kv: (-kv[1]["bytes"], kv[0]))
        for i, (k, v) in enumerate(kids):
            walk(v, prefix + ("" if depth == 0 else ("   " if last else "|  ")),
                 k + "\\", i == len(kids) - 1, depth + 1)

    walk(root, "", ".", True, 0)


def dat_items(path):
    c = edat.EdatContainer(path)
    try:
        return [(f.path, f.size) for f in c.files]
    finally:
        c.close()


def spk_items(path):
    """Mesh paths with the bytes of their vertex + index streams."""
    spk = spkmesh.Spk(path)
    out = []
    seen_v, seen_i = set(), set()
    for m in spk.meshes:
        size = 0
        try:
            for sp in spk.subparts(m):
                if sp[3] not in seen_v:              # shared buffers counted once
                    seen_v.add(sp[3]); size += spk.vbufs[sp[3]][1]
                if sp[2] not in seen_i:
                    seen_i.add(sp[2]); size += spk.ibufs[sp[2]][1]
        except Exception:
            pass
        out.append((m.path, size))
    return out


def leaf_list(node, path, out):
    for k in sorted(node["children"]):
        child = node["children"][k]
        p = path + "\\" + k if path else k
        if child["children"]:
            leaf_list(child, p, out)
        else:
            out.append(p)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("kind", choices=["dat", "spk", "install"])
    ap.add_argument("path", nargs="?")
    ap.add_argument("--depth", type=int, default=3)
    ap.add_argument("--files", default=None, help="list file paths under this prefix")
    ap.add_argument("--json", default=None)
    ap.add_argument("--min-bytes", type=int, default=0)
    args = ap.parse_args()

    if args.kind in ("dat", "spk"):
        if not args.path:
            raise SystemExit("usage: packtree.py dat|spk <path>")
        items = dat_items(args.path) if args.kind == "dat" else spk_items(args.path)
        root = build(items)
        print("%s  鈥? %d entries, %s" % (args.path, root["files"], human(root["bytes"])))
        show(root, args.depth)
        if args.files:
            hits = [p for p, _s in items if args.files.lower() in p.lower()]
            print("\n%d file(s) matching %r:" % (len(hits), args.files))
            for p in hits[:200]:
                print("   " + p)
        if args.json:
            json.dump(root, open(args.json, "w", encoding="utf-8"), ensure_ascii=False)
        return

    # install: one section per effective container
    import game_data

    g = game_data.GameData()
    containers = collections.Counter()
    for rel, f in g.files.values():
        containers[rel] += 1
    report = {}
    print("effective containers: %d" % len(containers))
    for rel, _n in containers.most_common():
        path = os.path.join(g.pc_dir, rel)
        size = os.path.getsize(path)
        if size < args.min_bytes:
            continue
        items = dat_items(path)
        root = build(items)
        report[rel.replace("\\", "/")] = {"bytes": size, "entries": root["files"],
                                          "tree": root}
        print("\n" + "=" * 78)
        print("%s  (%s, %d entries)" % (rel, human(size), root["files"]))
        show(root, args.depth)
    if args.json:
        os.makedirs(os.path.dirname(os.path.abspath(args.json)), exist_ok=True)
        json.dump(report, open(args.json, "w", encoding="utf-8"),
                  ensure_ascii=False, indent=1)
        print("\nwrote", args.json)


if __name__ == "__main__":
    main()

