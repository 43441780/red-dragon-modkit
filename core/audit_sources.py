"""Audit the 375 deep dossiers' `sources` lists and build a full sources index.

Reads (local files; no network):
  data/modules/deep/*.json      (machine-readable dossier, `sources` list)
  docs/modules/deep/*.md        (human dossier; checks source-ish section exists)
Writes:
  docs/modules/DEEP_SOURCES_INDEX.md
  data/reports/compliance_sources.json

Usage:
  python core\\audit_sources.py
  python core\\audit_sources.py --strict   # exit 1 if any hard gap (empty sources / no data source)

This is a *source bookkeeping* audit (coverage, empties, URLs, local refs), not a
legal opinion.  It never removes or rewrites dossier classifications; missing or
weak sources are reported for a later human/agent pass.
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
DEEP_JSON = os.path.join(ROOT, "data", "modules", "deep")
DEEP_MD = os.path.join(ROOT, "docs", "modules", "deep")
OUT_JSON = os.path.join(ROOT, "data", "reports", "compliance_sources.json")
OUT_MD = os.path.join(ROOT, "docs", "modules", "DEEP_SOURCES_INDEX.md")

URL_RE = re.compile(r"https?://[^\s<>)\]\"`，。；：！？（）]+")
DATA_RE = re.compile(r"(?<![\w-])data[\\/](?:ndf|reports|schema|modules|editor|orig)\b|everything\.ndfbin|schema_reference\.json|schema_classes\.json|schema_audit\.json|unit_catalog\.json")
LOCAL_REF_RE = re.compile(r"(?:docs|data|core|archive)[\\/][^\s`，。；、）)\]>\"']+")
HEADING_RE = re.compile(r"^#{1,4}\s.*(来源|出处|参考|引用|证据|复核)", re.M)


def _clean_url(u):
    return u.rstrip(".,;:!?。，；：！？）)]}>'\"")


def _norm(s):
    return " ".join(str(s).split())


def _categories(s):
    """Overlapping content-type tags for one source string (heuristic, documented)."""
    c = set()
    if URL_RE.search(s):
        c.add("external_url")
    low = s.lower()
    if DATA_RE.search(low):
        c.add("data")
    if "archive/" in low or "archive\\" in low:
        c.add("archive")
    if "docs/" in low or "docs\\" in low:
        c.add("docs")
    if "core/" in low or "core\\" in low or re.search(r"[\w.-]+\.py\b", s) or "script" in low:
        c.add("code")
    if not c:
        c.add("other")
    return c


def audit():
    jfiles = sorted(glob.glob(os.path.join(DEEP_JSON, "*.json")))
    classes = []
    all_sources = []
    url_classes = collections.defaultdict(set)
    domain_count = collections.Counter()
    domain_classes = collections.defaultdict(set)
    cat_count = collections.Counter()
    per_class = {}
    md_missing = []
    md_no_heading = []
    md_url_mismatch = []

    for jf in jfiles:
        cls = os.path.basename(jf)[:-5]
        try:
            d = json.load(open(jf, encoding="utf-8"))
        except Exception as exc:  # noqa: BLE001
            classes.append({"class": cls, "error": "json unreadable: %s" % exc})
            continue
        raw = d.get("sources")
        srcs = raw if isinstance(raw, list) else []
        norm_srcs = [_norm(s) for s in srcs if isinstance(s, str)]
        urls = []
        cats = collections.Counter()
        for s in srcs:
            if not isinstance(s, str):
                continue
            all_sources.append(s)
            for c in _categories(s):
                cats[c] += 1
                cat_count[c] += 1
            for u in URL_RE.findall(s):
                u = _clean_url(u)
                if not u:
                    continue
                if u not in urls:
                    urls.append(u)
                url_classes[u].add(cls)
        for u in urls:
            dom = urllib.parse.urlparse(u).netloc.lower()
            domain_count[dom] += 1
            domain_classes[dom].add(cls)

        md_path = os.path.join(DEEP_MD, cls + ".md")
        md_exists = os.path.exists(md_path)
        md_txt = open(md_path, encoding="utf-8").read() if md_exists else ""
        if not md_exists:
            md_missing.append(cls)
        md_has_heading = bool(HEADING_RE.search(md_txt))
        if md_exists and not md_has_heading:
            md_no_heading.append(cls)
        md_urls = set(_clean_url(u) for u in URL_RE.findall(md_txt))
        # URLs that are in JSON but not printed anywhere in the MD source-ish doc
        json_urls = set(urls)
        missing_md_urls = sorted(json_urls - md_urls)
        if missing_md_urls:
            md_url_mismatch.append(cls)

        flags = []
        if not isinstance(raw, list):
            flags.append("sources_not_list")
        if not srcs:
            flags.append("empty_sources")
        if any(not isinstance(s, str) or not s.strip() for s in srcs):
            flags.append("blank_or_nonstring_source")
        if len(srcs) < 3:
            flags.append("short_sources_lt3")
        if not any("data" in _categories(s) for s in srcs if isinstance(s, str)):
            flags.append("missing_data_source")
        if not urls:
            flags.append("no_external_url")
        if not md_exists:
            flags.append("missing_md")
        if md_exists and not md_has_heading:
            flags.append("md_no_source_heading")
        if missing_md_urls:
            flags.append("md_missing_some_json_urls")
        if len(norm_srcs) != len(set(norm_srcs)):
            flags.append("duplicate_source_text")
        if len(srcs) and all("DEEP_PLAN" in s for s in srcs if isinstance(s, str)):
            flags.append("only_deepplan")

        classes.append({
            "class": cls, "sources": len(srcs), "urls": len(urls),
            "domains": sorted(set(urllib.parse.urlparse(u).netloc.lower() for u in urls)),
            "categories": dict(cats), "flags": flags,
            "missing_md_urls": missing_md_urls[:20],
        })
        per_class[cls] = {
            "sources": len(srcs),
            "unique_source_texts": len(set(norm_srcs)),
            "urls": urls,
            "domains": sorted(set(urllib.parse.urlparse(u).netloc.lower() for u in urls)),
            "categories": dict(cats),
            "flags": flags,
            "md_present": md_exists,
            "md_source_heading": md_has_heading,
            "md_missing_json_urls": missing_md_urls,
        }

    hard_flags = {"empty_sources", "blank_or_nonstring_source", "missing_data_source",
                  "missing_md", "sources_not_list", "only_deepplan"}
    hard = sorted(c["class"] for c in classes if set(c.get("flags", [])) & hard_flags)
    summary = {
        "classes": len(classes),
        "json_files": len(jfiles),
        "md_present": len(classes) - len(md_missing),
        "empty_sources": sum(1 for c in classes if "empty_sources" in c.get("flags", [])),
        "missing_data_source": sum(1 for c in classes if "missing_data_source" in c.get("flags", [])),
        "no_external_url": sum(1 for c in classes if "no_external_url" in c.get("flags", [])),
        "sources_total": len(all_sources),
        "source_texts_unique": len(set(_norm(s) for s in all_sources)),
        "url_occurrences": sum(len(URL_RE.findall(s)) for s in all_sources),
        "unique_urls": len(url_classes),
        "domains": len(domain_count),
        "classes_with_external_url": len(classes) - sum(1 for c in classes if "no_external_url" in c.get("flags", [])),
        "md_no_source_heading": len(md_no_heading),
        "md_url_mismatch_classes": len(md_url_mismatch),
        "hard_gap_classes": hard,
    }
    return {
        "generated": time.strftime("%Y-%m-%d %H:%M:%S"),
        "scope": "data/modules/deep/*.json sources + docs/modules/deep/*.md source heading/URL presence",
        "note": "Heuristic source bookkeeping only; URLs/categories do not imply license verification or endorsement. Each source string may have several categories. external_url means the string contains an http(s) URL.",
        "summary": summary,
        "category_counts": dict(cat_count),
        "domains": [{"domain": d, "classes": len(domain_classes[d]), "unique_urls": sum(1 for u in url_classes if urllib.parse.urlparse(u).netloc.lower() == d)}
                    for d, _n in domain_count.most_common()],
        "classes": per_class,
        "url_index": [{"url": u, "classes": sorted(cs), "class_count": len(cs),
                       "domain": urllib.parse.urlparse(u).netloc.lower()}
                      for u, cs in sorted(url_classes.items(), key=lambda kv: (-len(kv[1]), kv[0]))],
        "md_missing_source_heading": md_no_heading,
        "md_url_mismatch_classes": md_url_mismatch,
    }


def _cell(s):
    return str(s).replace("|", "\\|").replace("\n", " ")


def render_md(rep):
    s = rep["summary"]
    lines = []
    lines.append("# 375 类深档 · 全库来源索引")
    lines.append("")
    lines.append("> 自动生成：`core/audit_sources.py` · " + rep.get("generated", "") + "。**请勿手改本索引**；修改请改各 `data/modules/deep/<类>.json` 的 `sources` 后重新运行脚本。")
    lines.append("")
    lines.append("深档逐类正文见 [deep/](<deep/>)；机器可读完整来源（逐条原文、URL、类别、红旗）见 [`data/reports/compliance_sources.json`](../../data/reports/compliance_sources.json)。")
    lines.append("")
    lines.append("## 总览")
    lines.append("")
    lines.append("| 指标 | 数值 |")
    lines.append("|---|---:|")
    lines.append("| 深档类数（JSON / MD） | %d / %d |" % (s["json_files"], s["md_present"]))
    lines.append("| `sources` 条目总数 | %d |" % s["sources_total"])
    lines.append("| 去重后的来源文本 | %d |" % s["source_texts_unique"])
    lines.append("| 含 http(s) URL 的条目 / 唯一 URL | %d / %d |" % (s["url_occurrences"], s["unique_urls"]))
    lines.append("| 带外部 URL 的类 | %d / %d |" % (s["classes_with_external_url"], s["classes"]))
    lines.append("| 仅内部依据（无 URL）的类 | %d |" % s["no_external_url"])
    lines.append("| 空来源类 | %d |" % s["empty_sources"])
    lines.append("| 缺少明确 `data/` 依据类 | %d |" % s["missing_data_source"])
    lines.append("| MD 缺少来源/证据类标题 | %d |" % s["md_no_source_heading"])
    lines.append("| MD 未出现 JSON 中全部 URL 的类 | %d |" % s["md_url_mismatch_classes"])
    lines.append("")
    lines.append("**口径**：`sources` 是各深档 JSON 中的原样列表；一条来源字符串可能同时命中多个类别（data/docs/archive/code/external_url/other）。`external_url` 只表示该条含 http(s) 链接，**不表示我们已核实该链接的许可或版权状态**。链接/来源的许可审计是后续步骤（见 `docs/COMPLIANCE_AUDIT.md`）。")
    lines.append("")
    lines.append("### 类别命中（按来源条目，可重叠）")
    lines.append("")
    lines.append("| 类别 | 条目数 |")
    lines.append("|---|---:|")
    for k, v in sorted(rep["category_counts"].items(), key=lambda kv: -kv[1]):
        lines.append("| %s | %d |" % (k, v))
    lines.append("")
    lines.append("### 外部域名（按出现类数 / 唯一 URL 数）")
    lines.append("")
    lines.append("| 域名 | 出现类数 | 唯一 URL 数 |")
    lines.append("|---|---:|---:|")
    for d in rep["domains"][:40]:
        lines.append("| `%s` | %d | %d |" % (d["domain"], d["classes"], d["unique_urls"]))
    lines.append("")
    if len(rep["domains"]) > 40:
        lines.append("（其余 %d 个域名见 `data/reports/compliance_sources.json` 的 `domains`。）" % (len(rep["domains"]) - 40))
        lines.append("")
    lines.append("## 来源缺口 / 待办")
    lines.append("")
    hard = ["empty_sources", "missing_data_source", "md_missing_source_heading", "md_missing_some_json_urls", "no_external_url"]
    for f in hard:
        names = sorted(k for k, v in rep["classes"].items() if f in v["flags"])
        if not names:
            continue
        lines.append("### %s（%d 类）" % (f, len(names)))
        lines.append("")
        if f in ("md_missing_source_heading", "md_missing_some_json_urls"):
            pass
        else:
            lines.append("、".join("`%s`" % n for n in names))
            lines.append("")
    lines.append("> `no_external_url` 只是说明该类只有内部来源（`data/`/`docs/`/`archive/`/`core/`）；不代表没有来源。真缺口是 `empty_sources` / `missing_data_source` / 缺失 MD。")
    lines.append("")
    lines.append("## 375 类来源索引（逐类）")
    lines.append("")
    lines.append("| 类（链接到 MD） | sources | 唯一 URL | 类别 | flags |")
    lines.append("|---|---:|---:|---|---|")
    for cls in sorted(rep["classes"]):
        v = rep["classes"][cls]
        cats = ",".join(k for k in ("data", "docs", "archive", "code", "external_url", "other") if v["categories"].get(k))
        flags = ",".join(v["flags"]) or "—"
        lines.append("| [%s](deep/%s.md) | %d | %d | %s | %s |" % (cls, cls, v["sources"], len(v["urls"]), cats or "—", flags))
    lines.append("")
    lines.append("## 外部 URL 索引（全量）")
    lines.append("")
    lines.append("每个唯一 URL 后列出引用它的类数及前 12 个类（完整逐类映射见 JSON `url_index`）。URL 中的特殊字符按 Markdown 链接转义可能影响点击，可复制；这些链接的许可/版权状态**尚未逐条核实**。")
    lines.append("")
    for item in rep["url_index"]:
        cs = item["classes"]
        shown = ", ".join(cs[:12]) + (" …" if len(cs) > 12 else "")
        u = item["url"]
        lines.append("- <%s> — %d 类: %s" % (u, len(cs), shown))
    lines.append("")
    lines.append("*自动生成；如需报告问题请改对应深档 JSON 的 `sources`，再运行 `python core\\audit_sources.py`。*")
    lines.append("")
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--strict", action="store_true", help="exit 1 if hard source gaps remain")
    a = ap.parse_args()
    rep = audit()
    os.makedirs(os.path.dirname(OUT_JSON), exist_ok=True)
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(rep, f, ensure_ascii=False, indent=1)
    with open(OUT_MD, "w", encoding="utf-8") as f:
        f.write(render_md(rep))
    s = rep["summary"]
    print("classes %(classes)d | sources %(sources_total)d | unique %(source_texts_unique)d | urls %(unique_urls)d | with_url %(classes_with_external_url)d | no_url %(no_external_url)d" % s)
    print("empty %(empty_sources)d | missing_data %(missing_data_source)d | md_no_heading %(md_no_source_heading)d | md_url_mismatch %(md_url_mismatch_classes)d" % s)
    if s["hard_gap_classes"]:
        print("HARD GAPS:", ", ".join(s["hard_gap_classes"]))
    print("wrote", os.path.relpath(OUT_MD, ROOT), "and", os.path.relpath(OUT_JSON, ROOT))
    if a.strict and s["hard_gap_classes"]:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
