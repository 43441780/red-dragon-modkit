"""Live, layered view of the game's own archives.

The install is not one flat data directory. Each patch depot is installed inside
the previous build id, forming one chain per install:

    Data\\WarGame\\PC\\48574\\49125\\49964\\...\\130278\\131544\\

Every layer contributes `.dat` containers (edat v1/v2).  Containers are overlaid
**by inner path**: a file in a newer layer replaces the same path from an older
layer, and an empty container simply contributes nothing.  So the effective
`pc\\mesh\\pack\\gfxdescriptor\\mesh_all.spk` is the newest one on disk, not the
base one — which matters, because patches ship complete replacement mesh packs.

    import game_data
    g = game_data.GameData()
    print(g.layers)                       # depot chain, oldest -> newest
    key, entry = [p for p in g.packs if 'mesh_all' in p[1].path][0]
    spk = g.pack_spk(key, entry)

The overlay index is cached in `data/reports/vfs_index.json` and rebuilt when any
`.dat` changes size or mtime.
"""
import argparse
import hashlib
import json
import os
import sys
import threading

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import edat
import spkmesh

DEFAULT_GAME = r"D:\Program Files\Epic Games\WargameRedDragon"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE_PATH = os.path.join(ROOT, "data", "reports", "vfs_index.json")
_LOCK = threading.RLock()


def _numeric_key(rel):
    """'130278\\131544' -> (130278, 131544); depot ids are install order."""
    out = []
    for part in rel.replace("/", os.sep).split(os.sep):
        if part.isdigit():
            out.append(int(part))
        else:
            out.append(0)
    return tuple(out)


class GameData(object):
    def __init__(self, game_dir=None, use_cache=True):
        self.game_dir = game_dir or os.environ.get("WARGAME_DIR") or DEFAULT_GAME
        self.pc_dir = os.path.join(self.game_dir, "Data", "WarGame", "PC")
        if not os.path.isdir(self.pc_dir):
            raise SystemExit("no WarGame install at %s" % self.pc_dir)
        self.layers = self._depot_chain()
        self.files = {}            # lower inner path -> (dat_rel, edat.EdatFile)
        self.packs = []            # [(dat_rel, EdatFile)] largest first
        self._handles = {}
        self._order = []
        self._build_overlay(use_cache)

    # ------------------------------------------------------------- discovery
    def _depot_chain(self):
        depots = set()
        for base, _dirs, files in os.walk(self.pc_dir):
            if any(f.lower().endswith(".dat") for f in files):
                depots.add(os.path.relpath(base, self.pc_dir))
        return sorted(depots, key=_numeric_key)

    def _dat_list(self):
        out = []
        for depot in self.layers:
            d = os.path.join(self.pc_dir, depot)
            for name in sorted(os.listdir(d)):
                if not name.lower().endswith(".dat"):
                    continue
                p = os.path.join(d, name)
                st = os.stat(p)
                out.append((depot, name, os.path.join(depot, name), st.st_size,
                            int(st.st_mtime)))
        return out

    # --------------------------------------------------------------- overlay
    def _build_overlay(self, use_cache):
        dats = self._dat_list()
        stamp = [[rel, size, mtime] for _dep, _n, rel, size, mtime in dats]
        if use_cache and os.path.isfile(CACHE_PATH):
            try:
                cached = json.load(open(CACHE_PATH, encoding="utf-8"))
            except Exception:
                cached = None
            if cached and cached.get("stamp") == stamp:
                self._load_cached(cached)
                return
        self._index_live(dats)
        try:
            os.makedirs(os.path.dirname(CACHE_PATH), exist_ok=True)
            json.dump({"stamp": stamp, "layers": self.layers,
                       "files": {k: [v[0], v[1].name, v[1].offset, v[1].size,
                                     v[1].checksum.hex(), v[1].group, v[1].index, v[1].path]
                                 for k, v in self.files.items()}},
                      open(CACHE_PATH, "w", encoding="utf-8"))
        except OSError:
            pass

    def _index_live(self, dats):
        for depot, _name, rel, _size, _mtime in dats:
            try:
                c = edat.EdatContainer(os.path.join(self.pc_dir, rel))
            except Exception:
                continue
            for f in c.files:
                self.files[f.path.lower()] = (rel, f)
            c.close()
        self._finish()

    def _load_cached(self, cached):
        for k, (rel, name, offset, size, cks, group, index, path) in cached["files"].items():
            f = edat.EdatFile(name, path, offset, size, bytes.fromhex(cks), group, index)
            self.files[k] = (rel, f)
        self._finish()

    def _finish(self):
        self.packs = sorted(((rel, f) for rel, f in self.files.values()
                             if f.path.lower().endswith(".spk") and f.size > 1024),
                            key=lambda kf: -kf[1].size)

    # ------------------------------------------------------------------ read
    def _container(self, dat_rel):
        c = self._handles.get(dat_rel)
        if c is None:
            c = edat.EdatContainer(os.path.join(self.pc_dir, dat_rel))
            self._handles[dat_rel] = c
            self._order.append(dat_rel)
            while len(self._order) > 4:              # keep a few handles only
                drop = self._order.pop(0)
                self._handles.pop(drop, None).close()
        return c

    def read(self, dat_rel, entry):
        with _LOCK:
            return self._container(dat_rel).read(entry)

    def read_path(self, inner_path):
        hit = self.files.get(inner_path.replace("/", "\\").lower())
        if hit is None:
            raise KeyError(inner_path)
        return self.read(*hit)

    def find(self, needle, ext=None):
        needle = needle.lower()
        out = []
        for key, (rel, f) in self.files.items():
            p = f.path.lower()
            if needle in p and (ext is None or p.endswith(ext)):
                out.append((rel, f))
        return out

    # ------------------------------------------------------------------- spk
    def pack_spk(self, dat_rel, entry=None, path=None):
        if entry is None:
            rel, entry = [kf for kf in self.packs
                          if kf[1].path.lower() == (path or "").replace("/", "\\").lower()][0]
        else:
            rel = dat_rel
        return spkmesh.Spk(data=self.read(rel, entry))

    def mesh_list(self, pack_index):
        rel, entry = self.packs[pack_index]
        spk = self.pack_spk(rel, entry)
        out = []
        for i, m in enumerate(spk.meshes):
            try:
                sps = spk.subparts(m)
                verts = sum(spk.vbufs[x[3]][2] for x in sps)
                tris = sum(spk.ibufs[x[2]][2] // 3 for x in sps)
            except Exception:
                verts = tris = 0
            out.append({"i": i, "skel": m.skeleton_index, "path": m.path,
                        "name": m.path.rsplit("\\", 1)[-1], "verts": verts, "tris": tris,
                        "bbox": [round(v, 1) for v in list(m.bbox_min) + list(m.bbox_max)]})
        return out

    # -------------------------------------------------------------- textures
    def texture_for(self, mesh_path):
        rel = mesh_path.replace("/", "\\").lower()
        parts = rel.split("\\")
        folder = "\\".join(parts[2:-1]) if len(parts) > 3 else "\\".join(parts[:-1])
        hits = self.find(folder + "\\", ".tgv")
        if not hits:
            hits = self.find(parts[-1].replace(".ase2ndfbin", ""), ".tgv")
        if not hits:
            return None

        def rank(kf):
            p = kf[1].path.lower()
            return (0 if "combinedds" in p else 1 if "diffuse" in p else 2, kf[1].size)

        hits.sort(key=rank)
        return hits[0]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--game", default=None)
    ap.add_argument("--find", default=None, help="substring of an inner path")
    ap.add_argument("--no-cache", action="store_true")
    args = ap.parse_args()
    g = GameData(args.game, use_cache=not args.no_cache)
    print("game dir :", g.game_dir)
    print("layers   : %d (oldest -> newest)" % len(g.layers))
    for l in g.layers:
        print("   ", l)
    print("overlay  : %d inner paths, %d spk packs" % (len(g.files), len(g.packs)))
    print("newest   :", g.layers[-1] if g.layers else "-")
    for rel, f in g.packs[:8]:
        print("   %11d  %s  [%s]" % (f.size, f.path, rel))
    if args.find:
        for rel, f in g.find(args.find)[:40]:
            print("   %11d  %s  [%s]" % (f.size, f.path, rel))


if __name__ == "__main__":
    main()
