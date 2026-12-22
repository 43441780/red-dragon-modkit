"""Restore the game install to the pristine files kept in data/orig/.

Only files whose pristine copy is genuinely current-build are restored; stale
backups are reported, never written.  Every overwritten file is first copied to
`archive/builds/pre-restore/<relative path>` so the operation is reversible.

    python core\\restore_orig.py            # status only
    python core\\restore_orig.py --apply    # restore + verify
"""
import argparse
import hashlib
import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import edat
import edat_write

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORIG = os.path.join(ROOT, "data", "orig")
BACKUP = os.path.join(ROOT, "archive", "builds", "pre-restore")
DEFAULT_GAME = os.environ.get("WARGAME_DIR") or r"D:\Program Files\Epic Games\WargameRedDragon"

# backups that are NOT the current build and must not be restored
STALE = {
    "_ZZ_Win_48574.orig": "旧构建备份：options.dic 渠道标记 PACT，当前为 RTS",
}

# same-size entry repairs inside a container (the base layer may not change size)
PATCHES = [{
    "backup": os.path.join(ROOT, "archive", "builds", "_texobject_t80x_backup",
                           "orig_64f7eef42a9a.blob"),
    "dat": "48574/ZZ_1.dat",
    "entry": r"pc\texturegroup\assets\3d\units\urss\t-80u\texobject_.ndfbin",
    "note": "基础层贴图绑定 T-80X -> T-80U（同长度原地替换）",
}]


def md5(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def mapping(game):
    pc = os.path.join(game, "Data", "WarGame", "PC")
    out = []
    for name in sorted(os.listdir(ORIG)):
        if not name.endswith(".orig") or name.endswith("_live.orig"):
            continue
        src = os.path.join(ORIG, name)
        if name.startswith("_ndfL_"):
            depot = name[len("_ndfL_"):-len(".orig")]
            dst = os.path.join(pc, depot, "NDF_Win.dat")
        elif name == "ZZ_1_131544.orig":
            dst = os.path.join(pc, "130278", "131544", "ZZ_1.dat")
        elif name == "_ZZ_Win_131544.orig":
            dst = os.path.join(pc, "130278", "131544", "ZZ_Win.dat")
        elif name == "_ZZ_Win_48574.orig":
            dst = os.path.join(pc, "48574", "ZZ_Win.dat")
        elif name == "_DataMap_48574.orig":
            dst = os.path.join(pc, "48574", "DataMap.dat")
        elif name == "WarGame3.exe.orig":
            dst = os.path.join(game, "WarGame3.exe")
        elif name == "NDF_Win_131544.orig":
            continue                     # duplicate of _ndfL_131544.orig
        else:
            continue
        out.append((name, src, dst, STALE.get(name)))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--game", default=DEFAULT_GAME)
    ap.add_argument("--apply", action="store_true")
    args = ap.parse_args()

    rows = mapping(args.game)
    todo, stale, missing = [], [], []
    print("%-28s %-12s %s" % ("backup", "status", "target"))
    for name, src, dst, note in rows:
        if not os.path.isfile(dst):
            missing.append((name, dst))
            print("%-28s %-12s %s" % (name, "NO-TARGET", dst))
            continue
        if note:
            stale.append(name)
            print("%-28s %-12s %s  (%s)" % (name, "STALE", dst, note))
            continue
        same = md5(src) == md5(dst)
        print("%-28s %-12s %s" % (name, "same" if same else "DIFFERS", dst))
        if not same:
            todo.append((name, src, dst))

    print("\nneed restore: %d   stale(skip): %d   missing: %d" % (len(todo), len(stale), len(missing)))

    # ---- same-size entry repairs -----------------------------------------
    pc = os.path.join(args.game, "Data", "WarGame", "PC")
    patch_todo = []
    print("\n%-52s %-10s %s" % ("entry patch", "status", "container"))
    for p in PATCHES:
        dat = os.path.join(pc, p["dat"].replace("/", os.sep))
        if not os.path.exists(p["backup"]) or not os.path.exists(dat):
            print("%-52s %-10s %s" % (p["entry"], "MISSING", dat))
            continue
        c = edat.EdatContainer(dat)
        hit = [f for f in c.files if f.path.lower() == p["entry"].lower()]
        cur = hashlib.md5(c.read(hit[0])).hexdigest() if hit else None
        c.close()
        want = hashlib.md5(open(p["backup"], "rb").read()).hexdigest()
        print("%-52s %-10s %s" % (p["entry"], "same" if cur == want else "DIFFERS", p["dat"]))
        if cur != want:
            patch_todo.append(p)

    if not args.apply:
        return
    if not todo and not patch_todo:
        print("nothing to restore")
        return

    for name, src, dst in todo:
        rel = os.path.relpath(dst, args.game)
        keep = os.path.join(BACKUP, rel)
        os.makedirs(os.path.dirname(keep), exist_ok=True)
        shutil.copy2(dst, keep)
        shutil.copy2(src, dst)
        ok = md5(src) == md5(dst)
        print("restored %-28s -> %-40s  %s" % (name, rel, "OK" if ok else "FAILED"))
        if not ok:
            raise SystemExit("verification failed for %s" % dst)

    for p in patch_todo:
        dat = os.path.join(pc, p["dat"].replace("/", os.sep))
        blob = open(p["backup"], "rb").read()
        edat_write.patch_inplace(dat, p["entry"], blob)
        c = edat.EdatContainer(dat)
        hit = [f for f in c.files if f.path.lower() == p["entry"].lower()][0]
        ok = hashlib.md5(c.read(hit)).hexdigest() == hashlib.md5(blob).hexdigest()
        c.close()
        print("patched  %-52s %s" % (p["entry"], "OK" if ok else "FAILED"))
        if not ok:
            raise SystemExit("verification failed for %s" % dat)
    print("\ncurrent files kept under", BACKUP)


if __name__ == "__main__":
    main()
