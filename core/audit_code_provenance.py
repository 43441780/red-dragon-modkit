"""Static provenance check of core/*.py against the archived old MIT toolkit.

This is a *similarity / bookkeeping* audit, not a legal opinion.  It compares each
current core Python file with every .py file in deprecated/red-dragon-modkit-v3
(or a supplied --old directory) using difflib, and writes:

  docs/CODE_PROVENANCE_AUDIT.md
  data/reports/code_provenance.json

The archived old repo is the same MIT-licensed repository; many v4 core files
are inherited from it.  External projects (ModdingSuite etc.) are handled in
THIRD_PARTY_NOTICES.md and docs/CODE_PROVENANCE_AUDIT.md; this script does not
download or compare external sources.
"""
import argparse
import difflib
import glob
import json
import os
import re
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CORE_DIR = HERE
OUT_JSON = os.path.join(ROOT, "data", "reports", "code_provenance.json")
OUT_MD = os.path.join(ROOT, "docs", "CODE_PROVENANCE_AUDIT.md")
OLD_CANDIDATES = [
    os.path.join(ROOT, "deprecated", "red-dragon-modkit-v3"),
    os.path.join(ROOT, "archive", "releases", "release_v3"),
]
# markers we deliberately searched for in core/*.py to see whether third-party
# project names/code licenses appear there.  A miss is NOT proof of absence of
# copied code; it is simply evidence for the written audit report.
MARKERS = ["moddingSuite", "is-consulting", "TK3600", "ev1313", "wgrd-cons", "AGPL",
           "BlackTeaRemos", "jy19-sherryok", "rd_mod", "ResidentMario", "WARNO-DATA"]
NEAR = 0.90
HIGH = 0.55


def find_old(arg=None):
    for c in ([arg] if arg else OLD_CANDIDATES):
        if c and os.path.isdir(c) and glob.glob(os.path.join(c, "**", "*.py"), recursive=True):
            return os.path.abspath(c)
    return None


def audit(old_root=None):
    old_root = find_old(old_root)
    if not old_root:
        raise SystemExit("No archived old toolkit found; pass --old <dir> (expects deprecated/red-dragon-modkit-v3)")
    old_files = sorted(glob.glob(os.path.join(old_root, "**", "*.py"), recursive=True))
    old_data = {}
    for of in old_files:
        try:
            old_data[of] = open(of, encoding="utf-8", errors="ignore").read()
        except Exception:
            pass
    matches = []
    new_files = []
    hit_markers = []
    for cf in sorted(glob.glob(os.path.join(CORE_DIR, "*.py"))):
        c = open(cf, encoding="utf-8", errors="ignore").read()
        cands = []
        for of, o in old_data.items():
            if not o:
                continue
            qr = difflib.SequenceMatcher(None, c, o).quick_ratio()
            if qr >= 0.5:
                cands.append((qr, of))
        cands.sort(key=lambda t: -t[0])
        best = (0.0, None)
        for _qr, of in cands[:5]:
            r = difflib.SequenceMatcher(None, c, old_data[of]).ratio()
            if r > best[0]:
                best = (r, of)
        if best[0] >= HIGH:
            matches.append({
                "core_file": os.path.basename(cf),
                "old_file": os.path.relpath(best[1], old_root).replace("\\", "/"),
                "similarity": round(best[0], 3),
                "core_bytes": len(c.encode("utf-8")),
                "old_bytes": len(old_data[best[1]].encode("utf-8")),
            })
        else:
            new_files.append(os.path.basename(cf))
        # Do not count this audit script itself: it necessarily mentions every
        # project name it is looking for.
        if os.path.basename(cf) != "audit_code_provenance.py":
            for mk in MARKERS:
                if mk.lower() in c.lower():
                    hit_markers.append({"core_file": os.path.basename(cf), "marker": mk})
    matches.sort(key=lambda x: (-x["similarity"], x["core_file"]))
    rep = {
        "generated": time.strftime("%Y-%m-%d %H:%M:%S"),
        "method": "difflib.SequenceMatcher over decoded UTF-8/ignore text, default autojunk; quick_ratio prefilter (>=0.5), exact ratio on top 5 candidates; best match per core/*.py against all archived .py files",
        "old_root": os.path.relpath(old_root, ROOT).replace("\\", "/"),
        "core_py_files": len(glob.glob(os.path.join(CORE_DIR, "*.py"))),
        "old_py_files": len(old_files),
        "threshold_near_identical": NEAR,
        "threshold_high_similarity": HIGH,
        "matches": matches,
        "new_or_low_similarity_files": new_files,
        "marker_hits": hit_markers,
        "license_context": {
            "root_license": "MIT (LICENSE), Copyright (c) 2026 red-dragon-modkit contributors",
            "old_repo_license": "MIT (deprecated/red-dragon-modkit-v3/LICENSE), same repository",
            "moddingSuite": "MIT, Copyright (c) 2021 Ian Staples; full text retained in THIRD_PARTY_NOTICES.md",
            "major_external_projects": {
                "ev1313/wgrd-cons-parsers": "AGPL-3.0 (reference only; no vendored code identified in this static pass)",
                "ev1313/wgrd-cons-tools": "AGPL-3.0 (reference only)",
                "BlackTeaRemos/WRG-Patcher": "Apache-2.0 (reference only)",
                "BlackTeaRemos/WGRD-Mod-Manager": "GPL-3.0 (reference only)",
                "BlackTeaRemos/WGRD-Mod-Toolkit": "NOASSERTION per GitHub API (reference/read docs only)",
                "jy19-sherryok/rd_mod": "no license detected by GitHub API (reference/read only)",
                "ResidentMario/wargame": "no license detected by GitHub API (cited manual)",
                "ResidentMario/wargame-data": "no license detected by GitHub API (cited data notes)",
                "dreamfarer/WARNO-DATA": "GPL-3.0, archived (cross-reference only)",
            },
        },
        "note": "Heuristic static audit only, not a legal opinion. It does not prove the absence of copied third-party code in new files; it records high-similarity inheritance from the old MIT repo and marker hits.",
    }
    return rep


def render(rep):
    m = rep["matches"]
    L = []
    L.append("# 代码来源与许可审计（2026-12-22）")
    L.append("")
    L.append("> 这是**静态、启发式**的来源审计，不是法律意见。自动脚本：`core/audit_code_provenance.py`；生成：`%s`；" % rep["generated"])
    L.append("> 机读结果：`data/reports/code_provenance.json`。只比对归档的旧 MIT 仓库源码，不联网比较外部项目实现。")
    L.append("")
    L.append("## 1. 结论摘要")
    L.append("")
    L.append("- `core/*.py`：%d 个；归档旧仓库 `.py`：%d 个。" % (rep["core_py_files"], rep["old_py_files"]))
    near = [x for x in m if x["similarity"] >= rep["threshold_near_identical"]]
    high = [x for x in m if rep["threshold_high_similarity"] <= x["similarity"] < rep["threshold_near_identical"]]
    L.append("- **近乎原样继承自旧 MIT 仓库**（相似度 ≥ %.2f）：%d 个。" % (rep["threshold_near_identical"], len(near)))
    L.append("- **高度相似**（%.2f–%.2f）：%d 个。" % (rep["threshold_high_similarity"], rep["threshold_near_identical"], len(high)))
    L.append("- 其余 **新写或低相似**：%d 个。" % len(rep["new_or_low_similarity_files"]))
    L.append("- 旧仓库与当前仓库使用同一 MIT 许可（`LICENSE`，Copyright (c) 2026 red-dragon-modkit contributors）。旧仓库归档保留原 `LICENSE` 与 `THIRD_PARTY_NOTICES.md`；ModdingSuite（MIT，Copyright (c) 2021 Ian Staples）的完整许可文本保留在根 `THIRD_PARTY_NOTICES.md`。")
    L.append("- 对 `core/*.py` 的项目名标记扫描（只作辅助证据）：`" + (", ".join(sorted(set(h["marker"] for h in rep["marker_hits"]))) or "无命中") + "`。**无命中不等于证明没有复制**；只说明这几个名称未以字符串出现在 core 源码里。")
    L.append("- 没有发现可以据此断言“直接复制的 AGPL/GPL 代码”的痕迹；但这**不是**对每个新文件的逐行来源证明。下一步可继续对外部项目许可证/链接做逐项核对。")
    L.append("")
    L.append("## 2. 与归档旧仓库高相似的 core 文件")
    L.append("")
    L.append("| core 文件 | 旧仓库文件 | 相似度 | 新文件字节 | 旧文件字节 |")
    L.append("|---|---|---:|---:|---:|")
    for x in m:
        L.append("| `%s` | `%s` | %.2f | %d | %d |" % (x["core_file"], x["old_file"], x["similarity"], x["core_bytes"], x["old_bytes"]))
    L.append("")
    L.append("**解释**：这些文件主要是 NDF/edat/模型工具链的既有代码；旧仓库本身为 MIT，且 `core/ndf.py`、`core/edat.py` 的文件头明确写着取材/移植自 ModdingSuite。把旧代码在新仓库中保留，需要保留原版权/许可通知；根 `LICENSE` 与 `THIRD_PARTY_NOTICES.md` 已保留。旧仓库的 `rdmodkit`/`model_tools` 与当前 `core/` 的对应关系不是逐条法律结论，遇到新的外部贡献应继续审计。")
    L.append("")
    L.append("## 3. 新旧文件分类")
    L.append("")
    L.append("- 高相似（≥ 0.55）共 %d 个，见上表。" % len(m))
    L.append("- 新写或低相似（< 0.55）%d 个：%s" % (len(rep["new_or_low_similarity_files"]), "、".join("`%s`" % x for x in rep["new_or_low_similarity_files"])))
    L.append("")
    L.append("这些新文件包括网页服务器、单位模型/深档知识库、导出器、来源审计脚本等。它们不应被说成“全部来自 ModdingSuite”；也不能仅凭缺少项目名标记就认定绝对没有第三方代码，需要后续抽查。")
    L.append("")
    L.append("## 4. 外部项目许可核对（GitHub API，截至审计日）")
    L.append("")
    L.append("| 项目 | GitHub 检测到的许可 | 我们怎么用 |")
    L.append("|---|---|---|")
    uses = {
        "ev1313/wgrd-cons-parsers": "只在来源/许可对照中提到；本静态扫描未发现 vendored 代码",
        "ev1313/wgrd-cons-tools": "只提到；未发现 vendored 代码",
        "BlackTeaRemos/WRG-Patcher": "只作为格式/布局对照文档引用",
        "BlackTeaRemos/WGRD-Mod-Manager": "只作为工具生态对照引用",
        "BlackTeaRemos/WGRD-Mod-Toolkit": "读其公开文档并在深档标注来源；不复制工具源码",
        "jy19-sherryok/rd_mod": "读其文档/结果作为对照与来源；不复制源码",
        "ResidentMario/wargame": "引用其公开手册作为来源与勘误对象",
        "ResidentMario/wargame-data": "引用其数据说明作为来源",
        "dreamfarer/WARNO-DATA": "同引擎后续作品的跨作品旁证（归档仓库）",
    }
    for k, v in rep["license_context"]["major_external_projects"].items():
        L.append("| [%s](https://github.com/%s) | %s | %s |" % (k, k, v, uses.get(k, "只引用来源")))
    L.append("")
    L.append("> 许可证字段来自 GitHub API 的自动识别。`NOASSERTION` / 未检测到许可**不等于**允许任意使用；我们在正文中把它们列为“仅参考/引用”，并在深档保留出处。若要复制其原文/代码，需逐项取得许可或改写为自有摘要。")
    L.append("")
    L.append("## 5. 要保留的许可文本 / 后续事项")
    L.append("")
    L.append("- [x] 根 `LICENSE` 保留旧仓库 MIT 版权行；旧归档保留原 `LICENSE` 与 `THIRD_PARTY_NOTICES.md`。")
    L.append("- [x] 根 `THIRD_PARTY_NOTICES.md` 明确当前 `core/ndf.py`、`ndf_container.py`、`edat.py`、`edat_write.py` 与 ModdingSuite（MIT）的关系，并保留其完整 MIT 文本。")
    L.append("- [x] 明确 MIT 只覆盖软件代码，不覆盖深档/游戏衍生统计/第三方引文。")
    L.append("- [ ] 下一轮：对外部 URL 做许可/可达性分类（特别是无许可项目、Steam/论坛/百度等引用是否只有摘要）；对深档中疑似整段引用做抽样，必要时改写为自己的摘要。")
    L.append("- [ ] 下一轮：如发现任何直接复制 AGPL/GPL/无许可项目的代码，独立重写或替换；本轮的相似度扫描只针对旧 MIT 仓库，不能覆盖全部外部项目。")
    L.append("")
    L.append("*自动生成；修改脚本 `core/audit_code_provenance.py` 后重新运行。*")
    L.append("")
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--old", default=None, help="archived old toolkit root (default deprecated/red-dragon-modkit-v3)")
    ap.add_argument("--out-json", default=OUT_JSON)
    ap.add_argument("--out-md", default=OUT_MD)
    a = ap.parse_args()
    rep = audit(a.old)
    os.makedirs(os.path.dirname(a.out_json), exist_ok=True)
    with open(a.out_json, "w", encoding="utf-8") as f:
        json.dump(rep, f, ensure_ascii=False, indent=1)
    with open(a.out_md, "w", encoding="utf-8") as f:
        f.write(render(rep))
    m = rep["matches"]
    print("core files %d | >0.90: %d | 0.55-0.90: %d | new/low: %d" %
          (rep["core_py_files"], sum(1 for x in m if x["similarity"] >= 0.90),
           sum(1 for x in m if 0.55 <= x["similarity"] < 0.90), len(rep["new_or_low_similarity_files"])))
    for x in m:
        print("  %.2f %-28s <- %s" % (x["similarity"], x["core_file"], x["old_file"]))
    print("marker hits:", rep["marker_hits"])
    print("wrote", os.path.relpath(a.out_json, ROOT), os.path.relpath(a.out_md, ROOT))
    return 0


if __name__ == "__main__":
    sys.exit(main())
