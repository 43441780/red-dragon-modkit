"""Coverage state for the module-by-module verification loop.

State file: data/modules/state.json
Universe  : the 84 module classes covered by docs/modules/01..06 (## headings).

    python core\\module_state.py status
    python core\\module_state.py next
    python core\\module_state.py set <class> <status> "<note>"
    python core\\module_state.py reset
    python core\\module_state.py render        # regenerate docs/modules/COVERAGE.md

Status values:
    pending      not yet reviewed in the verification loop
    static_ok    settled by static analysis (no in-game test needed)
    needs_test   static analysis inconclusive; a single-variable experiment is designed
    tested       in-game test ran and resolved the question
    needs_user   in-game test could not settle it (e.g. dynamic FX hard to judge from stills)
    skipped      not applicable / duplicate / not a module
"""
import glob
import json
import os
import re
import sys
import datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATE_PATH = os.path.join(ROOT, "data", "modules", "state.json")
COVERAGE_MD = os.path.join(ROOT, "docs", "modules", "COVERAGE.md")
DOCS = os.path.join(ROOT, "docs", "modules")

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
try:
    import class_gloss as CG
except Exception:  # noqa: BLE001
    CG = None

STATUSES = ["pending", "static_ok", "needs_test", "tested", "needs_user", "skipped"]
ICON = {"pending": "· wait", "static_ok": "OK static", "needs_test": "? test",
        "tested": "✓ tested", "needs_user": "→ user", "skipped": "– skip"}


def scanned_classes():
    """[(cls, group_file)] in document order."""
    out = []
    for f in sorted(glob.glob(os.path.join(DOCS, "0[1-6]-*.md"))):
        fname = os.path.basename(f)
        t = open(f, encoding="utf-8").read()
        for line in t.splitlines():
            if line.startswith("## "):
                h = line[3:].strip()
                if re.match(r"^T[A-Z]", h):
                    out.append((h, fname))
    return out


def _title(cls):
    if CG is not None:
        try:
            return CG.gloss(cls)[0]
        except Exception:  # noqa: BLE001
            pass
    return cls


def build():
    cls = scanned_classes()
    classes = {}
    order = []
    for c, g in cls:
        if c in classes:
            continue
        order.append(c)
        classes[c] = {"group": g, "title": _title(c), "status": "pending",
                      "note": "", "updated": "", "experiments": []}
    return {"schema": "wgr-module-coverage-v1", "created": "2026-12-21",
            "universe": len(order), "queue_order": order, "classes": classes,
            "log": []}


def load():
    if os.path.exists(STATE_PATH):
        return json.load(open(STATE_PATH, encoding="utf-8"))
    return build()


def save(st):
    os.makedirs(os.path.dirname(STATE_PATH), exist_ok=True)
    tmp = STATE_PATH + ".tmp"
    json.dump(st, open(tmp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    os.replace(tmp, STATE_PATH)


def render_md(st):
    by = {}
    for c in st["queue_order"]:
        by.setdefault(st["classes"][c]["group"], []).append(c)
    cnt = {}
    for c in st["queue_order"]:
        s = st["classes"][c]["status"]
        cnt[s] = cnt.get(s, 0) + 1
    lines = ["# 模块覆盖清单（自动进度）", "",
             "> 由 `core\\module_state.py` 生成；状态存 `data\\modules\\state.json`。",
             "> 状态：`pending` 未审 / `static_ok` 静态已解 / `needs_test` 待测试 / "
             "`tested` 已实测 / `needs_user` 留给用户 / `skipped`。", "",
             "**进度 %d / %d** —— " % (sum(cnt.get(s, 0) for s in ("static_ok", "tested", "needs_user", "skipped")), st["universe"]) +
             " · ".join("%s %d" % (ICON.get(s, s), cnt.get(s, 0)) for s in STATUSES), ""]
    for g in sorted(by):
        lines += ["## %s" % g, "", "| 类 | 中文名 | 状态 | 备注 |", "|---|---|---|---|"]
        for c in by[g]:
            e = st["classes"][c]
            note = (e.get("note") or "").replace("\n", " ").replace("|", "/")[:160]
            lines.append("| `%s` | %s | %s | %s |" % (c, e.get("title", ""),
                                                       ICON.get(e["status"], e["status"]), note))
        lines.append("")
    if st.get("log"):
        lines += ["## 最近记录", ""]
        for x in st["log"][-15:]:
            lines.append("- %s — %s" % (x.get("time", ""), x.get("text", "")))
        lines.append("")
    open(COVERAGE_MD, "w", encoding="utf-8").write("\n".join(lines))


def cmd_status(st, args):
    cnt = {}
    for c in st["queue_order"]:
        s = st["classes"][c]["status"]
        cnt[s] = cnt.get(s, 0) + 1
    print("universe %d: %s" % (st["universe"], cnt))
    nxt = next((c for c in st["queue_order"] if st["classes"][c]["status"] == "pending"), None)
    print("next pending:", nxt, "|", (st["classes"][nxt]["group"] if nxt else "-"))


def main():
    st = load()
    cmd = sys.argv[1] if len(sys.argv) > 1 else "status"
    if cmd == "reset":
        st = build(); save(st); render_md(st); print("reset ->", st["universe"], "classes"); return
    if cmd == "render":
        render_md(st); print("rendered", COVERAGE_MD); return
    if cmd == "next":
        cand = [c for c in st["queue_order"] if st["classes"][c]["status"] in ("pending", "needs_test")]
        print(json.dumps({"next": cand[:8], "total_open": len(cand),
                          "detail": {c: st["classes"][c] for c in cand[:3]}}, ensure_ascii=False, indent=1))
        return
    if cmd == "set":
        c, status, note = sys.argv[2], sys.argv[3], (sys.argv[4] if len(sys.argv) > 4 else "")
        if c not in st["classes"]:
            raise SystemExit("unknown class %s" % c)
        if status not in STATUSES:
            raise SystemExit("bad status %s" % status)
        e = st["classes"][c]
        e["status"] = status; e["note"] = note
        e["updated"] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
        st.setdefault("log", []).append({"time": e["updated"], "text": "%s → %s: %s" % (c, status, note[:200])})
        save(st); render_md(st); print("set", c, status); return
    if cmd == "log":
        st.setdefault("log", []).append({"time": datetime.datetime.now().strftime("%Y-%m-%d %H:%M"),
                                          "text": " ".join(sys.argv[2:])})
        save(st); render_md(st); return
    if cmd == "status":
        cmd_status(st, sys.argv[2:]); return
    if cmd == "groups":
        by = {}
        for c in st["queue_order"]:
            by.setdefault(st["classes"][c]["group"], []).append(c)
        for g in sorted(by):
            done = sum(1 for c in by[g] if st["classes"][c]["status"] != "pending")
            print("%s: %d/%d" % (g, done, len(by[g])))
        return
    raise SystemExit("unknown command " + cmd)


if __name__ == "__main__":
    main()
