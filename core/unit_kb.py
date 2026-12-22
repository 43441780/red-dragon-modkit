"""Knowledge-base lookup for the /unit object pages.

Deep dossiers live in data/modules/deep/<Class>.json (written by the deep-analysis
subagents, schema in docs/modules/DEEP_PLAN.md §2).  When no dossier exists yet we
fall back to the table catalogue (title / description / column meanings) and say
so in `source: "stub"`.
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEEP_DIR = os.path.join(ROOT, "data", "modules", "deep")
_INDEX = None


def _index():
    global _INDEX
    if _INDEX is None:
        import table_store as TS
        t = TS.TableStore().tables()
        idx = {}
        for group in ("tables", "others"):
            for x in t.get(group, []):
                idx[x["id"]] = x
        _INDEX = idx
    return _INDEX


def get(cls):
    path = os.path.join(DEEP_DIR, "%s.json" % cls)
    if os.path.exists(path):
        try:
            d = json.load(open(path, encoding="utf-8"))
            return {"source": "deep", "class": cls, "title_zh": d.get("title_zh", ""),
                    "summary": d.get("summary", ""), "what_it_does": d.get("what_it_does", ""),
                    "how_to_use": d.get("how_to_use", ""), "key_fields": d.get("key_fields", []),
                    "relations": d.get("relations", {}), "pitfalls": d.get("pitfalls", []),
                    "confidence": d.get("confidence", ""), "sources": d.get("sources", []),
                    "tests": d.get("tests", []), "open_questions": d.get("open_questions", []),
                    "status": d.get("status", "")}
        except Exception as exc:  # noqa: BLE001
            return {"source": "stub", "class": cls, "error": "deep dossier unreadable: %s" % exc,
                    "title_zh": "", "summary": "", "what_it_does": "", "how_to_use": "",
                    "key_fields": [], "pitfalls": [], "sources": [], "open_questions": []}
    x = _index().get(cls) or {}
    cols = x.get("columns") or []
    return {"source": "stub", "class": cls, "title_zh": x.get("title", "") or "",
            "summary": x.get("desc", "") or "",
            "what_it_does": "深度分析档案尚未生成（当前只显示表目录的标题/描述，供占位使用）。",
            "how_to_use": "", "confidence": "",
            "key_fields": [{"name": c.get("prop", ""), "type": c.get("type", ""),
                            "meaning": c.get("meaning", "")} for c in cols],
            "relations": {}, "pitfalls": [], "sources": [], "tests": [], "open_questions": []}
