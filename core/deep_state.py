"""Deep coverage state for the full 375-class study.

State: data/modules/deep_state.json  (375 classes from data/reports/schema_classes.json)
Queue priority: old-84 core modules -> remaining core tables -> old-84 subobjects ->
                remaining other tables (by instance count desc).

    python core\\deep_state.py status
    python core\\deep_state.py next [N]
    python core\\deep_state.py set <class> <status> "<note>"
    python core\\deep_state.py render
    python core\\deep_state.py reset
"""
import datetime
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATE = os.path.join(ROOT, "data", "modules", "deep_state.json")
OLD = os.path.join(ROOT, "data", "modules", "state.json")
DOC_MD = os.path.join(ROOT, "docs", "modules", "DEEP_COVERAGE.md")
KB_DIR = os.path.join(ROOT, "data", "modules", "deep")
SCHEMA_CLASSES = os.path.join(ROOT, "data", "reports", "schema_classes.json")

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

STATUSES = ["pending", "researching", "dossier_ok", "needs_test", "tested", "deep_done", "needs_user", "skipped"]
TERMINAL = ["deep_done", "tested", "needs_user", "skipped"]
ICON = {"pending": "· wait", "researching": "… agent", "dossier_ok": "? review", "needs_test": "? test",
        "tested": "✓ tested", "deep_done": "✓ deep", "needs_user": "→ user", "skipped": "– skip"}


def _tables_map():
    import table_store as TS
    ts = TS.TableStore()
    t = ts.tables()
    out = {}
    for group in ("tables", "others"):
        for x in t.get(group, []):
            out[x["id"]] = {"title": x.get("title", ""), "desc": x.get("desc", ""),
                            "count": x.get("count", 0), "group": "core" if group == "tables" else "other"}
    return out


def build():
    classes = json.load(open(SCHEMA_CLASSES, encoding="utf-8"))
    tm = _tables_map()
    old = []
    if os.path.exists(OLD):
        old = json.load(open(OLD, encoding="utf-8")).get("queue_order", [])
    core = [c for c in classes if tm.get(c, {}).get("group") == "core"]
    other = [c for c in classes if tm.get(c, {}).get("group") != "core"]
    order = []
    for part in ([c for c in old if c in core],
                 [c for c in core if c not in old],
                 [c for c in old if c not in core],
                 sorted(other, key=lambda c: -(tm.get(c, {}).get("count") or 0))):
        for c in part:
            if c not in order:
                order.append(c)
    for c in classes:
        if c not in order:
            order.append(c)
    info = {}
    oldstate = {}
    if os.path.exists(OLD):
        oldstate = json.load(open(OLD, encoding="utf-8")).get("classes", {})
    for c in order:
        m = tm.get(c, {})
        os_ = oldstate.get(c, {})
        info[c] = {"title": m.get("title", os_.get("title", "")), "count": m.get("count", 0),
                   "group": m.get("group", "other"), "status": "pending", "note": "",
                   "old_status": os_.get("status", ""), "dossier": "", "agent": "",
                   "confidence": "", "updated": ""}
    return {"schema": "wgr-deep-coverage-v1", "created": "2026-12-21",
            "universe": len(order), "queue_order": order, "classes": info, "log": []}


def load():
    if os.path.exists(STATE):
        return json.load(open(STATE, encoding="utf-8"))
    return build()


def save(st):
    os.makedirs(os.path.dirname(STATE), exist_ok=True)
    tmp = STATE + ".tmp"
    json.dump(st, open(tmp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    os.replace(tmp, STATE)


def render(st):
    cnt = {}
    for c in st["queue_order"]:
        s = st["classes"][c]["status"]
        cnt[s] = cnt.get(s, 0) + 1
    done = sum(cnt.get(s, 0) for s in TERMINAL)
    lines = ["# 全量 375 类 · 深度分析进度（DEEP_COVERAGE）", "",
             "> `core\\deep_state.py` 生成；状态在 `data\\modules\\deep_state.json`。",
             "> 状态：pending / researching / dossier_ok(待验收) / needs_test / tested / deep_done / needs_user / skipped", "",
             "**进度 %d / %d** —— " % (done, st["universe"]) +
             " · ".join("%s %d" % (ICON.get(s, s), cnt.get(s, 0)) for s in STATUSES), ""]
    for s in ("researching", "dossier_ok", "needs_test", "tested", "deep_done", "needs_user", "skipped"):
        if cnt.get(s):
            names = [c for c in st["queue_order"] if st["classes"][c]["status"] == s]
            lines.append("- **%s (%d)**：%s" % (s, len(names), "、".join("`%s`" % n for n in names[:40]) + ("…" if len(names) > 40 else "")))
    lines.append("")
    # groups summary
    for g, label in (("core", "核心表 core"), ("other", "其他表 other")):
        ids = [c for c in st["queue_order"] if st["classes"][c]["group"] == g]
        d = sum(1 for c in ids if st["classes"][c]["status"] in TERMINAL)
        lines.append("- %s：%d / %d" % (label, d, len(ids)))
    lines += ["", "## 按文档的队列（前 60 显示，完整见 JSON）", ""]
    for i, c in enumerate(st["queue_order"]):
        e = st["classes"][c]
        if i >= 60 and e["status"] == "pending":
            continue
        note = (e.get("note") or "").replace("\n", " ").replace("|", "/")[:120]
        lines.append("%d. `%s` — %s · %s — %s %s" % (i + 1, c, e.get("title", ""), e.get("group", ""),
                                                       ICON.get(e["status"], e["status"]), note))
    if st.get("log"):
        lines += ["", "## 最近记录", ""] + ["- %s — %s" % (x.get("time", ""), x.get("text", "")) for x in st["log"][-12:]]
    open(DOC_MD, "w", encoding="utf-8").write("\n".join(lines) + "\n")


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "status"
    if cmd == "reset":
        st = build(); save(st); render(st); print("reset", st["universe"]); return
    st = load()
    if cmd == "render":
        render(st); print("rendered", DOC_MD); return
    if cmd == "status":
        from collections import Counter
        cnt = Counter(e["status"] for e in st["classes"].values())
        print("universe", st["universe"], dict(cnt))
        nxt = [c for c in st["queue_order"] if st["classes"][c]["status"] == "pending"]
        print("next:", nxt[:5], "pending total", len(nxt)); return
    if cmd == "next":
        n = int(sys.argv[2]) if len(sys.argv) > 2 else 4
        todo = [c for c in st["queue_order"] if st["classes"][c]["status"] in ("pending", "needs_test", "dossier_ok")]
        for c in todo[:n]:
            e = st["classes"][c]
            print("%s | %s | %s | count=%s | old=%s" % (c, e["status"], e.get("title", ""), e.get("count"), e.get("old_status", "")))
        return
    if cmd == "set":
        c, status, note = sys.argv[2], sys.argv[3], (sys.argv[4] if len(sys.argv) > 4 else "")
        if c not in st["classes"]:
            raise SystemExit("unknown class " + c)
        if status not in STATUSES:
            raise SystemExit("bad status " + status)
        e = st["classes"][c]
        e["status"] = status; e["note"] = note
        e["updated"] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
        st.setdefault("log", []).append({"time": e["updated"], "text": "%s → %s %s" % (c, status, note[:160])})
        save(st); render(st); print("set", c, status); return
    if cmd == "resetclass":
        c = sys.argv[2]; st["classes"][c].update(status="pending", note="")
        save(st); render(st); print("reset", c); return
    if cmd == "log":
        st.setdefault("log", []).append({"time": datetime.datetime.now().strftime("%Y-%m-%d %H:%M"),
                                          "text": " ".join(sys.argv[2:])})
        save(st); render(st); return
    raise SystemExit("unknown command " + cmd)


if __name__ == "__main__":
    main()
