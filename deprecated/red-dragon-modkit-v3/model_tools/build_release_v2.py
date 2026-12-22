"""Build the v2.0.0 model/skeleton toolchain release package.

The package intentionally contains only tools/docs and no game assets.

    python tools\\build_release_v2.py            # build staging dir + zip
    python tools\\build_release_v2.py --dry-run  # list what would be packaged
    python tools\\build_release_v2.py --verify   # verify an existing zip

Outputs:
    exported/release_v2/                 staging directory
    exported/BigMek_ModelToolchain_v2.0.0.zip
"""
import argparse
import hashlib
import json
import os
import shutil
import sys
import zipfile
from datetime import datetime, timedelta, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT, "exported", "release_v2")
ZIP_PATH = os.path.join(ROOT, "exported", "BigMek_ModelToolchain_v2.0.0.zip")
VERSION = "2.0.0"

TOOLS = [
    "tools/model_io_v2.py",
    "tools/model_audit.py",
    "tools/rig_import.py",
    "tools/rig_uv_fill.py",
    "tools/blender_rig_export.py",
    "tools/tgv.py",
    "tools/texture_flower_test.py",
    "tools/mesh_materials.py",
    "tools/ndf.py",
    "tools/edat_write.py",
    "tools/bigmek_obj_inject.py",
    "tools/apoc_inject.py",
    "tools/geom.py",
    "tools/ibuf.py",
    "tools/lzplus.py",
    "tools/lzplus_emu.py",
    "tools/spkmesh.py",
    "tools/spk_dict.py",
    "tools/dat_splice_multi.py",
    "tools/dat_splice.py",
    "tools/edat.py",
    "tools/ndf_container.py",
    "tools/newpath_install.py",
    "tools/skeleton_lookup.py",
    "tools/skeleton_tree.py",
    "tools/skeleton_add_block.py",
    "tools/skeleton_rename_inplace.py",
    "tools/skeleton_custom_block.py",
    "tools/mesh_rebind_bone.py",
    "tools/pack_sections.py",
    "tools/copy_mesh_v8.py",
    "tools/validate_mesh_pack.py",
    "tools/game_data.py",
    "tools/install_build.py",
    "tools/build_release_v2.py",
]

DOCS = [
    "CHANGELOG.md",
    "docs/TOOLCHAIN_V2.md",
    "docs/TECHNICAL_DIFFICULTIES.md",
    "docs/RELEASE_NOTES_V2.md",
    "docs/MODELING_GUIDE.md",
    "docs/AUTO_OBJ_IMPORT_LOG.md",
    "docs/MODEL_IMPORT_PERF.md",
    "docs/MODEL_FORMAT_REFERENCE.md",
]

REQUIREMENTS = """numpy>=1.20
pefile>=2023.2.7
unicorn>=2.0.0
"""

README = """# Big Mek Model Toolchain v2.0.0

Wargame: Red Dragon 的本地模型/骨骼研究工具包。

## 安装

把压缩包解压到项目根目录，例如：

```text
D:\\DeepSeek Harnees\\WarGame Red Dragon\\
  tools\\
  docs\\
```

要求：

- Windows
- Python 3.10+
- `pip install -r requirements.txt`
- 本机安装 Wargame: Red Dragon（部分工具需要游戏路径定位数据）

工具中的路径常量默认指向项目目录；换机器时请修改 `ROOT` / `GAME` 常量。

## 快速命令

```powershell
python tools\\model_io_v2.py list --spk exported\\mesh_all.spk --filter t-80
python tools\\model_io_v2.py export-obj --spk exported\\mesh_all.spk --filter t-80 --out-file exported\\model.obj
python tools\\model_io_v2.py import-obj --obj exported\\model.obj --mesh-pack exported\\mesh_all.spk --target t-80x --out-spk exported\\injected.spk
```

新路径流程：

```powershell
python tools\\newpath_install.py status
python tools\\newpath_install.py install
python tools\\newpath_install.py restore
```

## 文档

- `docs/TOOLCHAIN_V2.md`：工具链、格式、完整流程
- `docs/TECHNICAL_DIFFICULTIES.md`：已知难点和失败案例
- `docs/RELEASE_NOTES_V2.md`：本版变更
- `docs/MODELING_GUIDE.md`：建模/导入指南（含 skeleton 章节）

## 安全

- 发布包不包含游戏原始资产、NDF、profile 或完整 dat；
- 修改游戏文件前先备份；
- 使用后必须恢复并校验 `pristine`。

## 许可

工具/文档由项目 DSH 维护；Wargame: Red Dragon 及其资产版权归 Eugen Systems 所有。
"""

NOTICE = """Wargame: Red Dragon is a trademark of Eugen Systems.
This package contains only project tools and documentation; no game assets are
included. Reverse-engineered format notes are provided for local interoperability
and modding research.
"""

EXAMPLES = """# v2 examples
# run from the project root that contains tools/ and exported/

$py = "python"

# 1. list target meshes
& $py tools\\model_io_v2.py list --spk exported\\_newpath_build\\mesh_all.spk --filter m1_abram

# 2. export
& $py tools\\model_io_v2.py export-obj --spk exported\\_newpath_build\\mesh_all.spk `
  --filter m1_abramx --out-file exported\\model3d\\m1_export.obj

# 3. import + dat
& $py tools\\model_io_v2.py import-obj --obj exported\\model3d\\selfmade_tank.obj `
  --mesh-pack exported\\_newpath_build\\mesh_all.spk --target m1_abramx `
  --out-spk exported\\_m1_selfmade_mesh.spk `
  --skeleton-all exported\\_m1_custom_skel_all_path.spk `
  --skeleton-us exported\\_m1_custom_skel_us_path.spk `
  --out-dat exported\\_m1_selfmade.dat
"""


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def rel(p):
    return p.replace("\\", "/")


def validate():
    missing = [r for r in TOOLS + DOCS if not os.path.isfile(os.path.join(ROOT, r))]
    if missing:
        raise SystemExit("missing sources:\n" + "\n".join(missing))


def build(dry_run=False):
    validate()
    files = TOOLS + DOCS
    if dry_run:
        for r in files:
            print(r)
        print("would package", len(files), "files ->", OUT_DIR)
        return 0

    if os.path.isdir(OUT_DIR):
        shutil.rmtree(OUT_DIR)
    os.makedirs(OUT_DIR, exist_ok=True)
    for r in files:
        src = os.path.join(ROOT, r)
        dst = os.path.join(OUT_DIR, r)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy2(src, dst)

    os.makedirs(os.path.join(OUT_DIR, "examples"), exist_ok=True)
    for name, text in (
        ("README.md", README),
        ("NOTICE.md", NOTICE),
        ("requirements.txt", REQUIREMENTS),
        ("examples/commands.ps1", EXAMPLES),
    ):
        p = os.path.join(OUT_DIR, name)
        with open(p, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)

    included = []
    for base, _dirs, names in os.walk(OUT_DIR):
        for n in names:
            p = os.path.join(base, n)
            relp = rel(os.path.relpath(p, OUT_DIR))
            included.append({"path": relp, "size": os.path.getsize(p),
                             "sha256": sha256(p)})
    included.sort(key=lambda x: x["path"])
    manifest = {
        "name": "Big Mek Model Toolchain",
        "version": VERSION,
        "kind": "local-release",
        "built_at": datetime.now(timezone(timedelta(hours=8))).isoformat(timespec="seconds"),
        "entrypoints": {
            "model_io_v2": "python tools/model_io_v2.py --help",
            "newpath": "python tools/newpath_install.py status",
        },
        "assets_excluded": True,
        "game_files_modified_by_build": False,
        "known_limitations": [
            "custom skeleton bone topology is experimental",
            "automatic OBJ binding is rigid to one bone",
            "skeleton dictionary must be renamed in place, never rebuilt",
            "game paths are local constants and may need editing",
        ],
        "files": included,
    }
    mp = os.path.join(OUT_DIR, "manifest.json")
    with open(mp, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(manifest, fh, ensure_ascii=False, indent=2)
        fh.write("\n")

    if os.path.isfile(ZIP_PATH):
        os.remove(ZIP_PATH)
    with zipfile.ZipFile(ZIP_PATH, "w", zipfile.ZIP_DEFLATED) as zf:
        for base, _dirs, names in os.walk(OUT_DIR):
            for n in sorted(names):
                p = os.path.join(base, n)
                arc = os.path.join("BigMek_ModelToolchain_v2.0.0",
                                   os.path.relpath(p, OUT_DIR))
                zf.write(p, arc)
    print("staging ", OUT_DIR)
    print("manifest", mp)
    print("zip     ", ZIP_PATH, os.path.getsize(ZIP_PATH), "bytes")
    print("files   ", len(included))
    return 0


def verify():
    if not os.path.isfile(ZIP_PATH):
        raise SystemExit("missing zip: " + ZIP_PATH)
    with zipfile.ZipFile(ZIP_PATH) as zf:
        bad = zf.testzip()
        if bad:
            raise SystemExit("corrupt zip member: " + bad)
        names = zf.namelist()
    print("zip ok:", ZIP_PATH, os.path.getsize(ZIP_PATH), "bytes,", len(names), "members")
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--verify", action="store_true")
    args = ap.parse_args()
    return verify() if args.verify else build(args.dry_run)


if __name__ == "__main__":
    sys.exit(main())
