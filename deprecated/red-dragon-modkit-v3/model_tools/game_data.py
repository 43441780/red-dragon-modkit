"""Live access to the game's own archives (Data\\WarGame\\PC\\<depot>\\*.dat).

Nothing is pre-extracted: every mesh and texture is read out of the `.dat`
files the running game uses, so a game update (new depot, new pack, new mesh)
is picked up automatically.

    import game_data
    g = game_data.GameData()
    for p in g.packs(): print(p)
    spk = g.pack_spk("pc/mesh/pack/gfxdescriptor/mesh_all.spk")
    ...
"""
import os
import sys
import threading

sys.path.insert(0, r"D:\DeepSeek Harnees\WarGame Red Dragon\tools")
import edat
import spkmesh

DEFAULT_GAME = r"D:\Program Files\Epic Games\WargameRedDragon"
_LOCK = threading.RLock()


class GameData(object):
    def __init__(self, game_dir=None):
        self.game_dir = game_dir or os.environ.get("WARGAME_DIR") or DEFAULT_GAME
        self.pc_dir = os.path.join(self.game_dir, "Data", "WarGame", "PC")
        self.dats = {}          # depot-relative name -> EdatContainer
        self.depot = None
        self._spk_cache = {}    # pack path -> spkmesh.Spk
        self._spk_order = []
        self.packs = []
        self._find_depot()

    # ------------------------------------------------------------- discovery
    def _candidates(self):
        out = []
        if not os.path.isdir(self.pc_dir):
            return out
        for depot in sorted(os.listdir(self.pc_dir)):
            d = os.path.join(self.pc_dir, depot)
            if not os.path.isdir(d):
                continue
            dats = sorted(f for f in os.listdir(d) if f.lower().endswith(".dat"))
            if dats:
                out.append((depot, d, dats))
        return out

    def _find_depot(self):
        """Pick the depot that actually contains the mesh packs (current install).

        Set WARGAME_DAT to a single .dat path to pin the view to that archive
        (useful for inspecting a patched depot that the auto-scan would not pick).
        """
        pinned = os.environ.get("WARGAME_DAT")
        if pinned and os.path.isfile(pinned):
            self.depot = "pinned"
            self.dats["pinned/" + os.path.basename(pinned)] = edat.EdatContainer(pinned)
            self._index_packs()
            return
        best = None
        for depot, d, dats in self._candidates():
            score = 0
            for name in dats:
                try:
                    c = edat.EdatContainer(os.path.join(d, name))
                except Exception:
                    continue
                score += sum(1 for f in c.files if f.path.lower().endswith(".spk"))
                c.close()
            if score and (best is None or score > best[1]):
                best = (depot, score, d)
        if best is None:
            raise SystemExit("no .dat with mesh packs under %s" % self.pc_dir)
        self.depot, _score, d = best
        for name in sorted(os.listdir(d)):
            if name.lower().endswith(".dat"):
                try:
                    self.dats[self.depot + "/" + name] = edat.EdatContainer(
                        os.path.join(d, name))
                except Exception:
                    pass
        self._index_packs()

    def _index_packs(self):
        self.packs = []
        for key, c in self.dats.items():
            for f in c.files:
                if f.path.lower().endswith(".spk") and f.size > 1024:
                    self.packs.append((key, f))
        self.packs.sort(key=lambda kf: -kf[1].size)

    # ------------------------------------------------------------------ read
    def read(self, dat_key, entry):
        return self.dats[dat_key].read(entry)

    def find(self, needle, ext=None):
        needle = needle.lower()
        out = []
        for key, c in self.dats.items():
            for f in c.files:
                p = f.path.lower()
                if needle in p and (ext is None or p.endswith(ext)):
                    out.append((key, f))
        return out

    # ------------------------------------------------------------------ spk
    def pack_spk(self, dat_key, entry=None, path=None):
        if entry is None:
            hits = [kf for kf in self.packs if kf[1].path.lower() == (path or "").lower()]
            if not hits:
                raise KeyError(path)
            dat_key, entry = hits[0]
        key = (dat_key, entry.path)
        with _LOCK:
            if key in self._spk_cache:
                return self._spk_cache[key]
            blob = self.read(dat_key, entry)
            spk = spkmesh.Spk(data=blob)
            self._spk_cache[key] = spk
            self._spk_order.append(key)
            while len(self._spk_order) > 2:          # keep memory bounded
                drop = self._spk_order.pop(0)
                self._spk_cache.pop(drop, None)
            return spk

    def mesh_list(self, pack_index):
        """[{i, path, name, verts, tris, bbox}] for one pack (cheap: headers only)."""
        dat_key, entry = self.packs[pack_index]
        spk = self.pack_spk(dat_key, entry)
        out = []
        for i, m in enumerate(spk.meshes):
            try:
                sps = spk.subparts(m)
                verts = sum(spk.vbufs[x[3]][2] for x in sps)
                tris = sum(spk.ibufs[x[2]][2] // 3 for x in sps)
            except Exception:
                verts = tris = 0
            out.append({"i": i, "skel": m.skeleton_index, "path": m.path, "name": m.path.rsplit("\\", 1)[-1],
                        "verts": verts, "tris": tris,
                        "bbox": [round(v, 1) for v in list(m.bbox_min) + list(m.bbox_max)]})
        return out

    # -------------------------------------------------------------- textures
    def texture_for(self, mesh_path):
        """Best-effort .tgv for a mesh: same unit folder, prefer CombinedDS."""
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
    g = GameData()
    print("game dir :", g.game_dir)
    print("depot    :", g.depot)
    print("packs    :", len(g.packs), " spk")
    for key, f in g.packs[:10]:
        print("   %10d  %s  [%s]" % (f.size, f.path, key.split("/")[-1]))
    if g.packs:
        t = g.texture_for("assets\\3d\\units\\us\\m1a1ha_abrams\\m1a1ha.ase2ndfbin")
        print("m1a1ha texture:", t[1].path if t else None)


if __name__ == "__main__":
    main()
