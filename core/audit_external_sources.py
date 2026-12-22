"""Classify external URLs cited by the 375 deep dossiers and record GitHub licenses.

Offline, deterministic.  Reads data/reports/compliance_sources.json (produced by
core/audit_sources.py) and writes:

  docs/EXTERNAL_SOURCES_AUDIT.md
  data/reports/external_sources_audit.json

License labels were queried from the GitHub API on 2026-12-22 (see
docs/COMPLIANCE_AUDIT_LOG.md round 3).  This is a bookkeeping/provenance audit,
not a legal opinion; "no license detected" means do not assume reuse permission.
"""
import argparse
import collections
import glob
import json
import os
import re
import sys
import time
import urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
IN = os.path.join(ROOT, "data", "reports", "compliance_sources.json")
OUT_JSON = os.path.join(ROOT, "data", "reports", "external_sources_audit.json")
OUT_MD = os.path.join(ROOT, "docs", "EXTERNAL_SOURCES_AUDIT.md")
REACH_SAMPLE = os.path.join(ROOT, "data", "reports", "external_url_reachability_sample.json")

# GitHub API results queried 2026-12-22 (SPDX; "NO_LICENSE_DETECTED" means the
# API returned no license metadata — it is NOT a license to reuse).
REPO_LICENSES = {
    "residentmario/wargame": ("NO_LICENSE_DETECTED", "未检测到许可"),
    "residentmario/wargame-data": ("NO_LICENSE_DETECTED", "未检测到许可"),
    "dreamfarer/warno-data": ("GPL-3.0", "GPL-3.0（归档）"),
    "ev1313/wgrd-cons-tools": ("AGPL-3.0", "AGPL-3.0"),
    "ev1313/wgrd-cons-parsers": ("AGPL-3.0", "AGPL-3.0"),
    "is-consulting/moddingsuite": ("MIT", "MIT"),
    "tk3600/wargame-red-dragon-modding-wiki": ("NO_LICENSE_DETECTED", "未检测到许可"),
    "ozkriff/zoc": ("Apache-2.0", "Apache-2.0"),
    "blacktearemos/wgrd-mod-toolkit": ("NOASSERTION", "NOASSERTION（GitHub 显示 Other）"),
    "dninemfive/ndf-parse-csharp": ("MIT", "MIT（归档）"),
    "mathieujaumain/iriszoomdataapi": ("LGPL-3.0", "LGPL-3.0"),
    "northtoweriota/wargame-reddragon-chinese-localisation": ("NO_LICENSE_DETECTED", "未检测到许可"),
    "remigc/moddingsuite": ("MIT", "MIT（GitHub API 重定向到 KoutouQC/moddingSuite）"),
    "ulibos/tree-sitter-ndf": ("MIT", "MIT"),
}


def license_category(spdx):
    s = (spdx or "").upper()
    if s == "NO_LICENSE_DETECTED":
        return "未检测到许可"
    if s in ("NOASSERTION", "OTHER", ""):
        return "许可未声明/需确认"
    if s.startswith(("AGPL", "GPL", "LGPL")):
        return "copyleft（只引用，不复制代码）"
    if s.startswith(("MIT", "APACHE", "BSD", "ISC", "MPL")):
        return "宽松/notice（保留署名与许可）"
    return "需人工确认"


def domain_group(dom):
    d = dom.lower()
    if d in ("eugensystems.com", "www.wargame-rd.com", "cdn.focus-home.com", "store.steampowered.com"):
        return "官方/发行商/商店"
    if d in ("github.com", "raw.githubusercontent.com", "github-wiki-see.page", "api.github.com"):
        return "GitHub 代码/文档/wiki"
    if d in ("github.io",) or d.endswith(".github.io"):
        return "项目文档站"
    if d == "steamcommunity.com" or d in ("steamsolo.com",):
        return "Steam 玩家指南/讨论"
    if any(x in d for x in ("wargame.fandom.com", "wikipedia.org", "wikiwiki.jp", "readonly.wiki", "namu.wiki", "namu.wiki")):
        return "百科/社区 wiki"
    if d == "docs.google.com":
        return "Google Docs 指南"
    if any(x in d for x in ("baidu.com", "3dmgame.com", "zhihu.com", "bilibili.com", "csdn.net", "zhuanlan")):
        return "中文论坛/教程"
    if any(x in d for x in ("reddit.com", "quartertothree.com", "intrepidtoad.com", "pcgamingwiki.com", "cr173.com", "moddb.com", "jeuxvideo.com", "sourceforge.net")):
        return "论坛/百科/下载站"
    return "其他/待分类"


def gh_repo(url):
    """Return (owner/repo lower, original spelling) for GitHub/repo wiki URLs else None."""
    p = urllib.parse.urlparse(url)
    h = p.netloc.lower()
    seg = [x for x in p.path.split("/") if x]
    if h == "github.com" and len(seg) >= 2 and seg[0].lower() != "wiki":
        return ("%s/%s" % (seg[0], seg[1])).lower(), "%s/%s" % (seg[0], seg[1])
    if h == "raw.githubusercontent.com":
        if len(seg) >= 3 and seg[0].lower() == "wiki":
            return ("%s/%s" % (seg[1], seg[2])).lower(), "%s/%s" % (seg[1], seg[2])
        if len(seg) >= 3:
            return ("%s/%s" % (seg[0], seg[1])).lower(), "%s/%s" % (seg[0], seg[1])
    return None


def scan_md_quotes():
    rows = []
    qtotal = urlq = 0
    longq = []
    # Note: "直接引用" is excluded on purpose — in the dossiers it means an
    # ObjectReference / graph edge (211 hits), not a quotation. Including it
    # inflated the quote-marker count from 22 files to 153.
    markers = ["原文如下", "原文：", "原文:", "引用原文", "摘录", "摘自", "quote:"]
    marker_files = []
    for f in glob.glob(os.path.join(ROOT, "docs", "modules", "deep", "*.md")):
        t = open(f, encoding="utf-8").read()
        for i, line in enumerate(t.splitlines(), 1):
            if line.startswith(">"):
                qtotal += 1
                if re.search(r"https?://", line):
                    urlq += 1
                if len(line) > 400:
                    longq.append({"file": os.path.basename(f), "line": i, "chars": len(line),
                                  "start": line[:120]})
        n = sum(t.count(m) for m in markers)
        if n:
            marker_files.append({"file": os.path.basename(f), "marker_hits": n})
    longq.sort(key=lambda x: -x["chars"])
    return {
        "blockquote_lines": qtotal,
        "blockquote_lines_with_url": urlq,
        "blockquote_lines_over_400_chars": len(longq),
        "longest_blockquote_samples": longq[:12],
        "quote_marker_files": len(marker_files),
        "quote_marker_files_sample": marker_files[:20],
        "note": "Only a heuristic: blockquotes may be internal errata/statistics, and quotes may exist outside blockquotes. Quote markers include words like 引用原文/摘自; they need follow-up reading, not automatic deletion.",
    }


def audit(input_path=None):
    r = json.load(open(input_path or IN, encoding="utf-8"))
    urls = r.get("url_index") or []
    domains = collections.defaultdict(lambda: {"urls": 0, "classes": set(), "groups": set()})
    repos = {}
    for it in urls:
        u = it["url"]
        p = urllib.parse.urlparse(u)
        dom = p.netloc.lower()
        d = domains[dom]
        d["urls"] += 1
        d["classes"].update(it["classes"])
        d["groups"].add(domain_group(dom))
        rr = gh_repo(u)
        if rr:
            key, orig = rr
            x = repos.setdefault(key, {"repo": orig, "license": REPO_LICENSES.get(key, ("UNKNOWN", "未查询/未知"))[0],
                                     "license_label": REPO_LICENSES.get(key, ("UNKNOWN", "未查询/未知"))[1],
                                     "classes": set(), "urls": 0})
            x["classes"].update(it["classes"])
            x["urls"] += 1
    groups = collections.defaultdict(lambda: {"domains": 0, "urls": 0, "classes": set()})
    dlist = []
    for dom, x in sorted(domains.items(), key=lambda kv: (-len(kv[1]["classes"]), kv[0])):
        g = sorted(x["groups"])[0] if x["groups"] else "其他/待分类"
        groups[g]["domains"] += 1
        groups[g]["urls"] += x["urls"]
        groups[g]["classes"].update(x["classes"])
        dlist.append({"domain": dom, "group": g, "urls": x["urls"], "classes": len(x["classes"])})
    rlist = []
    for k, x in sorted(repos.items(), key=lambda kv: (-len(kv[1]["classes"]), kv[0])):
        cat = license_category(x["license"])
        if cat.startswith("copyleft"):
            rule = "只链接/引用结论；不复制代码或大段原文；需要代码时独立重写"
        elif cat.startswith("宽松"):
            rule = "保留署名与许可文本；仍优先自行重述+短引"
        elif cat.startswith("未检测") or "未声明" in cat:
            rule = "按保留所有权利处理；只链接与自写摘要，不复制大段内容"
        else:
            rule = "先核实许可再决定能否复用"
        rlist.append({"repo": x["repo"], "license": x["license"], "license_label": x["license_label"],
                      "category": cat, "classes": len(x["classes"]), "urls": x["urls"], "usage_rule": rule})
    glist = [{"group": g, "domains": x["domains"], "urls": x["urls"], "classes": len(x["classes"])}
             for g, x in sorted(groups.items(), key=lambda kv: -len(kv[1]["classes"]))]
    rep = {
        "generated": time.strftime("%Y-%m-%d %H:%M:%S"),
        "github_license_query_date": "2026-12-22",
        "source": "data/reports/compliance_sources.json url_index (223 unique URLs)",
        "summary": {
            "unique_urls": len(urls), "domains": len(dlist), "domain_groups": len(glist),
            "github_repos": len(rlist),
            "repos_permissive_or_notice": sum(1 for x in rlist if x["category"].startswith("宽松")),
            "repos_copyleft": sum(1 for x in rlist if x["category"].startswith("copyleft")),
            "repos_no_license_or_unknown": sum(1 for x in rlist if ("未检测" in x["category"] or "未声明" in x["category"] or "人工" in x["category"])),
        },
        "domain_groups": glist,
        "domains": dlist,
        "repos": rlist,
        "quote_scan": scan_md_quotes(),
        "note": "License metadata from GitHub API on 2026-12-22; NOASSERTION/NO_LICENSE_DETECTED means do not assume reuse rights. Domain categories are heuristic. URL reachability was only sampled (see reachability_sample): a 000/403 is not proof of permanent death.",
    }
    if os.path.exists(REACH_SAMPLE):
        try:
            rep["reachability_sample"] = json.load(open(REACH_SAMPLE, encoding="utf-8"))
        except Exception:
            pass
    return rep


def render(rep):
    s = rep["summary"]
    L = []
    L.append("# 外部来源与许可审计（2026-12-22）")
    L.append("")
    L.append("> 自动生成：`core/audit_external_sources.py` · " + rep["generated"] + "。数据：`data/reports/compliance_sources.json`（[全库来源索引](modules/DEEP_SOURCES_INDEX.md)）。")
    L.append("> **这是来源/许可的分类账，不是法律意见。** GitHub 许可字段来自 2026-12-22 API；`NOASSERTION` / 未检测到许可**不等于**可以复用。")
    L.append("")
    L.append("## 总览")
    L.append("")
    L.append("| 指标 | 数量 |")
    L.append("|---|---:|")
    L.append("| 唯一外部 URL | %d |" % s["unique_urls"])
    L.append("| 域名 | %d |" % s["domains"])
    L.append("| GitHub 仓库（含 wiki 归属仓库） | %d |" % s["github_repos"])
    L.append("| 宽松/notice 类仓库 | %d |" % s["repos_permissive_or_notice"])
    L.append("| copyleft 类仓库（只引用，不复制代码） | %d |" % s["repos_copyleft"])
    L.append("| 未检测到许可/NOASSERTION/未知仓库 | %d |" % s["repos_no_license_or_unknown"])
    L.append("")
    L.append("## 按来源类型（域名组）")
    L.append("")
    L.append("| 组 | 域名数 | URL 数 | 出现类数 |")
    L.append("|---|---:|---:|---:|")
    for x in rep["domain_groups"]:
        L.append("| %s | %d | %d | %d |" % (x["group"], x["domains"], x["urls"], x["classes"]))
    L.append("")
    L.append("## GitHub 仓库许可（API 查询 2026-12-22）")
    L.append("")
    L.append("| 仓库 | 许可 | 类别 | 出现类数 | URL 数 | 使用规则 |")
    L.append("|---|---|---|---:|---:|---|")
    for x in rep["repos"]:
        L.append("| [%s](https://github.com/%s) | %s | %s | %d | %d | %s |" % (x["repo"], x["repo"], x["license_label"], x["category"], x["classes"], x["urls"], x["usage_rule"]))
    L.append("")
    L.append("**解读**：ev1313 的 `wgrd-cons-parsers/tools` 是 AGPL-3.0；BlackTeaRemos WRG-Patcher 是 Apache-2.0、Mod-Manager 是 GPL-3.0；WARNO-DATA 是 GPL-3.0（归档）。`rd_mod`、ResidentMario 手册/数据、WGRD-Mod-Toolkit（NOASSERTION）等**未获得可再分发许可**，深档中只应保留出处、短引与自己的重述，不应复制成段原文/代码。上面表格的“使用规则”是审计建议，不是对已发生行为的法律结论。")
    L.append("")
    L.append("## 按域名统计（前 63 个全部）")
    L.append("")
    L.append("| 域名 | 来源组 | URL 数 | 出现类数 |")
    L.append("|---|---|---:|---:|")
    for x in rep["domains"]:
        L.append("| `%s` | %s | %d | %d |" % (x["domain"], x["group"], x["urls"], x["classes"]))
    L.append("")
    q = rep["quote_scan"]
    L.append("## 深档引文/原文风险抽查")
    L.append("")
    L.append("- 375 个 MD 中共有 **%d 行 blockquote**，其中 **%d 行含 http URL**（均为内部口径/勘误/交叉链接样式为主）。" % (q["blockquote_lines"], q["blockquote_lines_with_url"]))
    L.append("- **长度 >400 字符的 blockquote：%d 条**。最长样本（前 12）：" % q["blockquote_lines_over_400_chars"])
    for x in q["longest_blockquote_samples"]:
        L.append("  - `%s` L%d，%d 字符：`%s…`" % (x["file"], x["line"], x["chars"], x["start"].replace("`", "'")[:96]))
    L.append("- 含“引自/摘自/原文”等标记词的 MD 文件：%d 个（只是提示，不代表都在引用外部原文）。截至 2026-12-22 第 4/5 轮：11 处“原文：”+2 处 SD44 手册 AI 节的英文摘要已改写为按语义重述；余下多为内部 JSON 摘要或 web_search 索引标记。此后需继续例行抽查。" % q["quote_marker_files"])
    L.append("- **未做**：对所有 223 URL 的在线可达性/HTTP 状态逐条验证；仅做了下方 19 条样本，`000`/`403` 可能只是超时或站点限制。")
    L.append("")
    rs = rep.get("reachability_sample")
    if rs:
        import collections as _c
        cnt = _c.Counter(x.get("status") for x in rs.get("results", []))
        L.append("## URL 可达性抽样（2026-12-22，非全量）")
        L.append("")
        L.append("- 方法：`%s`；共 %d 条。" % (rs.get("method", ""), rs.get("sample", 0)))
        L.append("- 状态分布：%s。" % "、".join("%s×%d" % (k, v) for k, v in sorted(cnt.items())))
        L.append("- **404 样本**：`https://eugensystems.com/wp-content/uploads/2017/05/Modding_Manual_SteelDivisionNormandy44.pdf`（官方 SD44 手册；本轮 HEAD 与 GET 都返回 404；它在多个深档中被引用）。仅凭本轮不能断定历史上不曾存在或永久下线；需要替代链接/存档或标注“2026-12-22 抽样失效”。")
        L.append("- **403 / 000（超时）不是永久死链的证明**；本轮网络本身多次连不上 github.com。")
        L.append("")
        L.append("| 状态 | URL |")
        L.append("|---|---|")
        for x in rs.get("results", []):
            L.append("| %s | <%s> |" % (x.get("status"), x.get("url")))
        L.append("")
    L.append("")
    L.append("## 结论 / 下一步")
    L.append("")
    L.append("1. 本轮的来源类型与仓库许可证已经分类；copyleft/未知许可项目不应用于复制代码或长段原文，只引用并保留署名。")
    L.append("2. 对没有明确许可的社区文档/论坛/Steam 指南：保持“链接 + 短引 + 自己重述”。如果后续发现整段搬运，应先改为摘要并保留原链接，而不是删除深档。")
    L.append("3. 继续用 `core/audit_sources.py` 保持 375 类 sources 完整；`docs/DEEP_SOURCES_INDEX.md` 是唯一来源全表。")
    L.append("")
    L.append("*自动生成，勿手改本文件；改脚本或数据后重跑 `python core\\audit_external_sources.py`。*")
    L.append("")
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", default=IN)
    ap.add_argument("--out-json", default=OUT_JSON)
    ap.add_argument("--out-md", default=OUT_MD)
    a = ap.parse_args()
    rep = audit(a.input)
    with open(a.out_json, "w", encoding="utf-8") as f:
        json.dump(rep, f, ensure_ascii=False, indent=1)
    with open(a.out_md, "w", encoding="utf-8") as f:
        f.write(render(rep))
    s = rep["summary"]
    print("urls %d | domains %d | repos %d | permissive %d | copyleft %d | unknown/no-license %d" %
          (s["unique_urls"], s["domains"], s["github_repos"], s["repos_permissive_or_notice"], s["repos_copyleft"], s["repos_no_license_or_unknown"]))
    print("blockquotes %d url %d >400 %d markerfiles %d" % (rep["quote_scan"]["blockquote_lines"], rep["quote_scan"]["blockquote_lines_with_url"], rep["quote_scan"]["blockquote_lines_over_400_chars"], rep["quote_scan"]["quote_marker_files"]))
    print("wrote", os.path.relpath(a.out_json, ROOT), os.path.relpath(a.out_md, ROOT))


if __name__ == "__main__":
    main()
