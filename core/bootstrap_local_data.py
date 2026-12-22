"""Rebuild the editor's local, git-ignored game data from YOUR OWN game.

The public repo intentionally ships no raw game NDF and no localisation dump.
Run this once (and whenever the game updates):

    python core\\bootstrap_local_data.py
    python core\\bootstrap_local_data.py --game "D:\\...\\WargameRedDragon"
    python core\\bootstrap_local_data.py --ndf-dat data\\orig\\NDF_Win_131544.orig

It writes only local, git-ignored files:
  data/ndf/everything.ndfbin           <- pc\\ndf\\patchable\\gfx\\everything.ndfbin from your installation
  data/editor/localisation_tc.json     <- pc\\localisation\\tc\\**\\*.dic (325 files, if that pack is installed)

Nothing is uploaded or written back to the game.  The game directory comes
from --game, else the WARGAME_DIR environment variable, else the developer
default path.  --ndf-dat allows extracting from a pristine NDF_Win.dat backup
instead of the live (possibly already-modded) installation container.
"""
import argparse
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

NDF_PATH = os.path.join(ROOT, "data", "ndf", "everything.ndfbin")
LOC_PATH = os.path.join(ROOT, "data", "editor", "localisation_tc.json")
INNER = r"pc\ndf\patchable\gfx\everything.ndfbin"
DEFAULT_GAME = os.environ.get("WARGAME_DIR") or r"D:\Program Files\Epic Games\WargameRedDragon"


def _extract_ndf_from_dat(dat_path):
    import edat
    c = edat.EdatContainer(dat_path)
    hits = [f for f in c.files if (f.path or "").lower() == INNER.lower()]
    if not hits:
        c.close()
        raise SystemExit("NDF_Win.dat 里找不到条目: %s" % INNER)
    blob = c.read(hits[0])
    c.close()
    return blob


def main():
    ap = argparse.ArgumentParser(description="Extract local NDF/localisation from your game (git-ignored).")
    ap.add_argument("--game", default=None, help="Wargame Red Dragon install directory")
    ap.add_argument("--ndf-dat", default=None, help="optional explicit NDF_Win.dat (e.g. pristine backup)")
    ap.add_argument("--force", action="store_true", help="overwrite already extracted local files")
    a = ap.parse_args()
    game = a.game or os.environ.get("WARGAME_DIR") or DEFAULT_GAME
    if not os.path.isdir(os.path.join(game, "Data", "WarGame", "PC")):
        raise SystemExit("找不到游戏目录（需包含 Data\\WarGame\\PC）: %s\n可用 --game 或环境变量 WARGAME_DIR 指定。" % game)

    need_ndf = a.force or not os.path.exists(NDF_PATH)
    need_loc = a.force or not os.path.exists(LOC_PATH)
    if not need_ndf and not need_loc:
        print("本地数据已存在：")
        print(" ", NDF_PATH)
        print(" ", LOC_PATH)
        print("如需重新从游戏提取，请加 --force。")
        return 0

    import game_data
    t0 = time.time()
    print("索引游戏（第一次会扫描 dat 容器，可能需要几十秒）…")
    g = game_data.GameData(game_dir=game)

    if need_ndf:
        if a.ndf_dat:
            blob = _extract_ndf_from_dat(a.ndf_dat)
            source = a.ndf_dat
        else:
            try:
                rel, f = g.files[INNER.lower()]
            except KeyError:
                raise SystemExit("游戏叠加视图中找不到 %s。请确认游戏版本完整。" % INNER)
            blob = g.read(rel, f)
            source = os.path.join(g.pc_dir, rel)
        if not blob.startswith(b"EUG0\x00\x00\x00\x00CNDF"):
            raise SystemExit("提取结果不是 CNDF/NDF 文件（前 12 字节 %r）" % blob[:12])
        os.makedirs(os.path.dirname(NDF_PATH), exist_ok=True)
        tmp = NDF_PATH + ".tmp"
        with open(tmp, "wb") as fh:
            fh.write(blob)
        os.replace(tmp, NDF_PATH)
        print("everything.ndfbin: %d bytes  <- %s" % (len(blob), source))

    if need_loc:
        import schema_audit
        idx, files = schema_audit.load_dic_index(g, "tc")
        if not files:
            print("警告：游戏未安装 tc（繁体中文）语言包，未生成 localisation_tc.json；编辑器可用但中文标签会缺失。")
        else:
            payload = {
                "meta": {
                    "lang": "tc",
                    "dic_files": files,
                    "entries": len(idx),
                    "generated": time.strftime("%Y-%m-%d %H:%M:%S"),
                    "note": "u64 LocalisationHash -> Traditional Chinese text, rebuilt locally from this user's installed game .dic files. Git-ignored; not redistributed.",
                },
                "entries": {str(k): v for k, v in sorted(idx.items())},
            }
            os.makedirs(os.path.dirname(LOC_PATH), exist_ok=True)
            tmp = LOC_PATH + ".tmp"
            with open(tmp, "w", encoding="utf-8") as fh:
                json.dump(payload, fh, ensure_ascii=False, separators=(",", ":"))
            os.replace(tmp, LOC_PATH)
            print("localisation_tc.json: %d entries from %d .dic files (tc)" % (len(idx), files))

    print("完成（%.1fs）。本地提取文件已由 .gitignore 忽略；不要把它们提交回公开仓库。" % (time.time() - t0))
    print("下一步: python core\\table_server.py --port 8766")
    return 0


if __name__ == "__main__":
    sys.exit(main())
