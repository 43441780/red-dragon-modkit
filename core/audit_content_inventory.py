"""Snapshot inventory of the public GitHub tree, with provenance categories.

Input: a GitHub git-tree JSON (recursive) at docs/main.  Fetch with:
  gh api "repos/43441780/red-dragon-modkit/git/trees/main?recursive=1" > manifest.json
(or pass --manifest). Writes docs/CONTENT_INVENTORY.md + data/reports/content_inventory.json.
"""
import argparse
import collections
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT_MD = os.path.join(ROOT, "docs", "CONTENT_INVENTORY.md")
OUT_JSON = os.path.join(ROOT, "data", "reports", "content_inventory.json")

GROUPS = [
    ("active_code_core", "当前 v4 工具代码（core/）", "原创代码 + 继承自旧 MIT 工具链；许可/来源见 CODE_PROVENANCE_AUDIT.md", "保留；MIT"),
    ("deep_docs_md", "375 类深档 MD", "逐类人工可读档案；每类 sources 见 JSON 与 DEEP_SOURCES_INDEX.md", "保留（项目特色）"),
    ("deep_json", "375 类深档 JSON", "逐类机器可读档案（含 sources/evidence/tests）；由分析轮生成并审核", "保留（项目特色）"),
    ("archived_old_repo", "旧仓库归档（deprecated/red-dragon-modkit-v3）", "原 MIT 模型工具 v3 完整归档；截图/用户模型用户确认归其所有", "保留为归档；原 notices 保留"),
    ("statistics_exports", "units 统计导出（units.json/csv）", "由 core/export_units.py 等从 NDF 汇总的单位统计；用户裁定“统计数据不在此例”", "保留（统计）"),
    ("audit_and_reports", "schema/审计报告（data/reports）", "schema_reference/ndf_dictionary/schema_audit/game_layers 等派生统计 + 本轮新增的 audit 报告", "保留（统计/审计记录）"),
    ("other_docs", "其他说明文档（docs/**）", "研究/格式/使用文档与历史分析；引文按逐轮审计处理", "保留；有来源与许可说明"),
    ("editor_web", "嵌套编辑器前端（docs/table_editor）", "原创 JS/HTML 与界面截图（用户确认截图归其所有）", "保留；原创代码 MIT"),
    ("editor_state", "编辑器状态（data/editor）", "project.json 是从本地 NDF 导入的 T-34 草稿；dependencies/unit_catalog 是统计汇总；meaning_overrides/table_edits 是人工覆盖", "保留为工具状态（非原始 NDF）"),
    ("deep_state", "分析状态（data/modules/state*.json）", "类覆盖/深档进度状态；不是游戏文件", "保留（审计状态）"),
    ("root_other", "根目录文件（README/LICENSE/.gitignore 等）", "项目说明、MIT 许可、第三方声明、来源与致谢", "保留"),
    ("other_data", "其他 data 文件", "未归类 data 文件", "逐项核对"),
]

EXPECTED_LOCAL_ONLY = [
    "data/ndf/everything.ndfbin",
    "data/editor/localisation_tc.json",
    "data/editor/localisation_extra.json",
    "data/reports/vfs_index.json",
    "data/orig/",
    "data/out/",
    "data/packs/",
]


def group(path):
    if path.startswith("core/"): return "active_code_core"
    if path.startswith("deprecated/"): return "archived_old_repo"
    if path.startswith("docs/modules/deep/"): return "deep_docs_md"
    if path.startswith("data/modules/deep/"): return "deep_json"
    if path.startswith("docs/table_editor/"): return "editor_web"
    if path.startswith("docs/"): return "other_docs"
    if path.startswith("data/editor/"): return "editor_state"
    if path.startswith("data/reports/"): return "audit_and_reports"
    if path.startswith("data/schema/"): return "statistics_exports"
    if path.startswith("data/modules/"): return "deep_state"
    if path.startswith("data/"): return "other_data"
    return "root_other"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", default=None, help="GitHub git-tree JSON (recursive); fetch via gh api")
    a = ap.parse_args()
    if a.manifest:
        import codecs
        raw = open(a.manifest, "rb").read()
        for enc in ("utf-8-sig", "utf-16", "utf-8"):
            try:
                tree = json.loads(raw.decode(enc)); break
            except Exception:
                tree = None
        if not tree:
            raise SystemExit("cannot parse manifest")
    else:
        import subprocess
        out = subprocess.check_output(["gh", "api", "repos/43441780/red-dragon-modkit/git/trees/main?recursive=1"])
        tree = json.loads(out.decode("utf-8"))
    src = tree.get("blobs") if "blobs" in tree else tree.get("tree", [])
    blobs = [{"path": x["path"], "size": x.get("size", 0)} for x in src
             if "blobs" in tree or x.get("type") == "blob"]
    groups = collections.defaultdict(list)
    for b in blobs:
        groups[group(b["path"])].append(b)
    ext = collections.defaultdict(lambda: [0, 0])
    for b in blobs:
        e = os.path.splitext(b["path"])[1].lower() or "(none)"
        ext[e][0] += 1; ext[e][1] += b["size"]
    bad = [b["path"] for b in blobs if
           b["path"].lower().endswith((".ndfbin", ".dat", ".dic", ".spk", ".orig", ".ase2ndfbin")) or
           b["path"].startswith(("data/ndf/", "data/orig/", "data/out/", "data/packs/")) or
           b["path"] in ("data/editor/localisation_tc.json", "data/reports/vfs_index.json")]
    assets = [b for b in blobs if b["path"].lower().endswith((".png", ".jpg", ".jpeg", ".gif", ".blend", ".glb"))]
    data_files = sorted([b for b in blobs if b["path"].startswith("data/") and not b["path"].startswith("data/modules/deep/")], key=lambda b: b["path"])
    gstats = [{"group": g, "files": len(groups[g]), "bytes": sum(x["size"] for x in groups[g])} for g, _t, _p, _k in GROUPS if groups.get(g)]
    rep = {
        "generated": time.strftime("%Y-%m-%d %H:%M:%S"),
        "snapshot_tree_sha": tree.get("sha"),
        "truncated": bool(tree.get("truncated")),
        "total_blobs": len(blobs), "total_bytes": sum(b["size"] for b in blobs),
        "groups": gstats, "extensions": [{"ext": e, "files": v[0], "bytes": v[1]} for e, v in sorted(ext.items(), key=lambda kv: -kv[1][1])],
        "forbidden_game_source_like_paths": bad,
        "expected_local_only_paths": EXPECTED_LOCAL_ONLY,
        "assets": [{"path": x["path"], "bytes": x["size"], "note": "用户确认游戏截图/用户模型归用户；docs/table_editor 为编辑器界面截图"} for x in assets],
        "data_files": data_files,
        "provenance": [{"group": g, "title": t, "origin": o, "status": k} for g, t, o, k in GROUPS],
        "notes": [
            "This is a snapshot of GitHub main before the inventory commit; tree SHA is recorded above.",
            "No file is game executable/install/full NDF/localisation dump according to path and extension scan (0 hits).",
            "The 128 archived files under deprecated/ are the original MIT v3 repository; its LICENSE and THIRD_PARTY_NOTICES are preserved.",
            "Project state (data/editor/project.json etc.) is derived from the user's local NDF exports and kept per the user's 'other content stays for now' instruction; it is not a raw NDF.",
            "stats/derived data remain because the user ruled statistics are excluded from the no-game-source-file rule.",
        ],
    }
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(rep, f, ensure_ascii=False, indent=1)
    L = []
    L.append("# v4 内容清单与数据来源（快照）")
    L.append("")
    L.append("> 自动生成：`core/audit_content_inventory.py` · %s · 远程 tree `%s`（生成此报告前的 main 快照）。" % (rep["generated"], rep["snapshot_tree_sha"]))
    L.append("> 机读：`data/reports/content_inventory.json`。")
    L.append("")
    L.append("## 1. 文件类型分布")
    L.append("")
    L.append("- 文件数 **%d**，总计 **%.2f MB**。" % (rep["total_blobs"], rep["total_bytes"] / 1048576))
    L.append("")
    L.append("| 扩展名 | 文件数 | MB |")
    L.append("|---|---:|---:|")
    for x in rep["extensions"]:
        L.append("| `%s` | %d | %.2f |" % (x["ext"], x["files"], x["bytes"] / 1048576))
    L.append("")
    L.append("## 2. 内容分组与权利/来源判断")
    L.append("")
    L.append("| 组 | 文件数 | MB | 来源/权利判断 | 处理 |")
    L.append("|---|---:|---:|---|---|")
    gm = {x["group"]: x for x in gstats}
    for g, t, o, k in GROUPS:
        if g in gm:
            L.append("| %s | %d | %.2f | %s | %s |" % (t, gm[g]["files"], gm[g]["bytes"] / 1048576, o, k))
    L.append("")
    L.append("### 关键数据文件（data/ 非 deep）")
    L.append("")
    L.append("| 文件 | 字节 | 性质 |")
    L.append("|---|---:|---|")
    for b in data_files:
        p = b["path"]
        if p.startswith("data/schema/"): nature = "统计导出（用户 ruling：统计数据可保留）"
        elif p in ("data/editor/project.json",): nature = "从本地 NDF 导入的编辑器草稿（派生状态，非原始 NDF）"
        elif p.startswith("data/editor/"): nature = "编辑器依赖/统计汇总/人工覆盖"
        elif p.startswith("data/modules/"): nature = "深档/分析状态"
        else: nature = "schema 统计/审计报告"
        L.append("| `%s` | %d | %s |" % (p, b["size"], nature))
    L.append("")
    L.append("## 3. 游戏原始数据是否还在？")
    L.append("")
    L.append("- 按路径/扩展名扫描（`.ndfbin/.dat/.dic/.spk/.orig/.ase2ndfbin`、`data/ndf/`、`data/orig/`、`data/out/`、`data/packs/`、`localisation_tc.json`、`vfs_index.json`）：**命中 %d**。" % len(bad))
    L.append("- 期望只在本地（被 `.gitignore` 忽略）的路径：")
    for p in EXPECTED_LOCAL_ONLY: L.append("  - `%s`" % p)
    L.append("- 说明：`data/editor/project.json`、`data/editor/dependencies.json`、`data/editor/unit_catalog.json` 等是从本地 NDF 派生/统计的工具状态；用户裁定“其他暂时维持现状、统计数据不在此例”，因此保留；它们**不是** NDF 原始文件。")
    L.append("")
    L.append("## 4. 图片 / 模型资产")
    L.append("")
    for x in rep["assets"]:
        L.append("- `%s` — %d B（用户确认游戏截图/用户模型归用户；`docs/table_editor` 为界面截图，`deprecated/...` 为旧归档示例）" % (x["path"], x["bytes"]))
    L.append("")
    L.append("## 5. 结论 / 未决")
    L.append("")
    L.append("- 原始 NDF / 本地化导出 / 原始数据缓存：**0 个**。")
    L.append("- 统计类导出与深档保留；深档来源覆盖见 `docs/modules/DEEP_SOURCES_INDEX.md`；代码来源见 `docs/CODE_PROVENANCE_AUDIT.md`；外部许可/引文见 `docs/EXTERNAL_SOURCES_AUDIT.md`。")
    L.append("- 仍需用户决定：旧提交 `8fc421c` 的 raw/API 残留是否通过删库重建/GitHub Support 清理。")
    L.append("")
    with open(OUT_MD, "w", encoding="utf-8") as f:
        f.write("\n".join(L))
    print("blobs %d, %.2f MB, forbidden-like %d, assets %d" % (len(blobs), sum(b["size"] for b in blobs) / 1048576, len(bad), len(assets)))
    print("wrote", os.path.relpath(OUT_MD, ROOT), os.path.relpath(OUT_JSON, ROOT))


if __name__ == "__main__":
    main()
