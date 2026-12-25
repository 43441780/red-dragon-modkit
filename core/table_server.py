"""Local web server for the NDF table editor (stdlib only).

    python core\\table_server.py              # http://127.0.0.1:8766/
    python core\\table_server.py --port 9000

Pages / API:
    GET  /                              docs/table_editor/index.html
    GET  /api/tables                    catalogue (curated + other classes)
    GET  /api/table/<Class>?q&offset&limit   rows (cells as display text)
    GET  /api/row/<objectId>            all properties of one object
    POST /api/row/<objectId>/set        {"prop": "...", "text": "@123"}  save one cell
    POST /api/row/<objectId>/reset      {"prop": "..."}  revert cell
    POST /api/row/<objectId>/reset_all  revert row
    GET  /api/status                    store stats / edits file path
The pristine NDF is only read; edits live in data/editor/table_edits.json.
"""
import argparse
import json
import os
import sys
import threading
import traceback
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from table_store import EDITS_PATH, OVERRIDES_PATH, TableStore
import nest_graph as NG
import assemble_model as AM
import unit_kb as UK
import export_game as EG

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INDEX = os.path.join(ROOT, "docs", "table_editor", "index.html")
UNITS_INDEX = os.path.join(ROOT, "docs", "table_editor", "units_index.html")
NEST_INDEX = os.path.join(ROOT, "docs", "table_editor", "nesting.html")
ASSEMBLE_INDEX = os.path.join(ROOT, "docs", "table_editor", "assemble.html")
UNIT_INDEX = os.path.join(ROOT, "docs", "table_editor", "unit.html")
UNIT_JS = os.path.join(ROOT, "docs", "table_editor", "unit.js")

_lock = threading.Lock()
_store = None
_graph = None


def nest_graph():
    global _graph
    if _graph is None:
        _graph = NG.NestGraph(store())
    return _graph


def store():
    global _store
    if _store is None:
        _store = TableStore()
    return _store


class Handler(BaseHTTPRequestHandler):
    server_version = "RDTableEditor/1.0"

    def log_message(self, fmt, *args):
        pass

    def _send(self, code, body=b"", ctype="application/json; charset=utf-8"):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        if body:
            self.wfile.write(body)

    def _json(self, obj, code=200):
        self._send(code, json.dumps(obj, ensure_ascii=False).encode("utf-8"))

    def _body(self):
        n = int(self.headers.get("Content-Length") or 0)
        if not n:
            return {}
        try:
            return json.loads(self.rfile.read(n).decode("utf-8"))
        except ValueError:
            return {}

    def do_GET(self):
        u = urlparse(self.path)
        path, qs = u.path, parse_qs(u.query)
        try:
            if path in ("/", "/index.html", "/units"):
                # 2026-12-22: the public entry is now the unit table only.
                # The old all-classes table editor stays reachable by direct URL /tables
                # (no longer linked from the main navigation).
                if not os.path.exists(UNITS_INDEX):
                    return self._send(500, b"units_index.html missing", "text/plain")
                self._send(200, open(UNITS_INDEX, "rb").read(), "text/html; charset=utf-8")
            elif path in ("/tables", "/tables.html", "/editor"):
                self._send(200, open(INDEX, "rb").read(), "text/html; charset=utf-8")
            elif path == "/api/tables":
                with _lock:
                    self._json(store().tables())
            elif path.startswith("/api/table/"):
                cls = path[len("/api/table/"):]
                q = (qs.get("q") or [""])[0]
                offset = int((qs.get("offset") or ["0"])[0] or 0)
                limit = int((qs.get("limit") or ["50"])[0] or 50)
                with _lock:
                    self._json(store().table_page(cls, q, offset, limit))
            elif path.startswith("/api/row/"):
                oid = int(path.rsplit("/", 1)[1])
                with _lock:
                    self._json(store().row_detail(oid))
            elif path == "/api/labels":
                raw = (qs.get("ids") or [""])[0]
                out = {}
                with _lock:
                    s = store()
                    for x in raw.split(",")[:5000]:
                        try:
                            oid = int(x)
                        except ValueError:
                            continue
                        o = s.m.by_id.get(oid)
                        if o is not None:
                            out[str(oid)] = {"cls": s.m.cls(o), "label": s.m.debug.get(oid) or ""}
                self._json(out)
            elif path in ("/nesting", "/nesting.html"):
                if not os.path.exists(NEST_INDEX):
                    return self._send(500, b"nesting.html missing", "text/plain")
                self._send(200, open(NEST_INDEX, "rb").read(), "text/html; charset=utf-8")
            elif path in ("/unit", "/unit.html"):
                if not os.path.exists(UNIT_INDEX):
                    return self._send(500, b"unit.html missing", "text/plain")
                self._send(200, open(UNIT_INDEX, "rb").read(), "text/html; charset=utf-8")
            elif path in ("/unit.js", "/table_editor/unit.js"):
                if not os.path.exists(UNIT_JS):
                    return self._send(500, b"unit.js missing", "text/plain")
                self._send(200, open(UNIT_JS, "rb").read(), "application/javascript; charset=utf-8")
            elif path in ("/assemble", "/assemble.html"):
                if not os.path.exists(ASSEMBLE_INDEX):
                    return self._send(500, b"assemble.html missing", "text/plain")
                self._send(200, open(ASSEMBLE_INDEX, "rb").read(), "text/html; charset=utf-8")
            elif path == "/api/assemble/state":
                with _lock:
                    self._json(AM.AssembleModel().state())
            elif path == "/api/assemble/graph":
                uid = (qs.get("unit") or [""])[0]
                with _lock:
                    self._json(AM.AssembleModel().graph(uid))
            elif path == "/api/assemble/info":
                ref = (qs.get("ref") or [""])[0]
                with _lock:
                    d = AM.AssembleModel().info(ref)
                    d["kb"] = UK.get(d.get("cls") or "")
                    self._json(d)
            elif path == "/api/assemble/localisation":
                with _lock:
                    self._json(AM.localisation_payload())
            elif path == "/api/assemble/catalog":
                with _lock:
                    self._json({"units": AM.unit_catalog()})
            elif path == "/api/nesting/units":
                with _lock:
                    self._json(nest_graph().units())
            elif path == "/api/nesting":
                root = (qs.get("root") or ["Unit_T34_85M"])[0]
                sel = (qs.get("selectors") or ["0"])[0] == "1"
                with _lock:
                    g = nest_graph()
                    cache = getattr(g, "_webcache", None)
                    if cache is None:
                        cache = {}
                        g._webcache = cache
                    key = (root, sel)
                    if key not in cache:
                        cache[key] = g.build(root, skip_selectors=not sel)
                    self._json(cache[key])
            elif path == "/api/status":
                with _lock:
                    s = store()
                    self._json({"objects": len(s.m.n.objects), "edited_cells": s.edited_cells_count(),
                                "meaning_overrides": s.meaning_override_count(),
                                "title_overrides": s.title_override_count(),
                                "edits_path": EDITS_PATH, "overrides_path": OVERRIDES_PATH})
            else:
                self._send(404, b"not found", "text/plain")
        except KeyError as exc:
            self._json({"error": str(exc)}, 404)
        except Exception as exc:  # noqa: BLE001
            traceback.print_exc()
            self._json({"error": str(exc)}, 500)

    def do_POST(self):
        path = urlparse(self.path).path
        try:
            if path == "/api/assemble/op":
                d = self._body()
                with _lock:
                    am = AM.AssembleModel()
                    r = am.op(d)
                    c = am.check()
                    r["check"] = {"errors": c["errors"][:60], "warnings": c["warnings"][:60],
                                  "error_count": len(c["errors"]), "warning_count": len(c["warnings"])}
                    self._json(r)
            elif path == "/api/assemble/export_game":
                d = self._body()
                with _lock:
                    r = EG.export_game(out_dir=d.get("out_dir") or EG.OUT_DIR, install=False)
                    self._json(r)
            elif path == "/api/assemble/install_game":
                d = self._body()
                with _lock:
                    r = EG.export_game(out_dir=d.get("out_dir") or EG.OUT_DIR, install=True,
                                       game_dir=d.get("game_dir") or None)
                    self._json(r)
            elif path == "/api/assemble/restore_game":
                d = self._body()
                with _lock:
                    r = EG.restore_game(game_dir=d.get("game_dir") or None)
                    self._json(r)
            elif path == "/api/meaning/set":
                d = self._body()
                with _lock:
                    self._json(store().set_meaning(d.get("cls", ""), d.get("prop", ""), d.get("text", "")))
            elif path == "/api/meaning/reset":
                d = self._body()
                with _lock:
                    self._json(store().reset_meaning(d.get("cls", ""), d.get("prop", "")))
            elif path == "/api/title/set":
                d = self._body()
                with _lock:
                    self._json(store().set_title(d.get("cls", ""), d.get("text", "")))
            elif path == "/api/title/reset":
                d = self._body()
                with _lock:
                    self._json(store().reset_title(d.get("cls", "")))
            elif path.startswith("/api/row/") and path.endswith("/set"):
                oid = int(path.split("/")[3])
                d = self._body()
                with _lock:
                    r = store().set_cell(oid, d.get("prop", ""), d.get("text", ""))
                    self._json(r)
            elif path.startswith("/api/row/") and path.endswith("/reset_all"):
                oid = int(path.split("/")[3])
                with _lock:
                    self._json(store().reset_row(oid))
            elif path.startswith("/api/row/") and path.endswith("/reset"):
                oid = int(path.split("/")[3])
                d = self._body()
                with _lock:
                    self._json(store().reset_cell(oid, d.get("prop", "")))
            else:
                self._send(404, b"not found", "text/plain")
        except (ValueError, KeyError) as exc:
            self._json({"error": str(exc)}, 400)
        except Exception as exc:  # noqa: BLE001
            traceback.print_exc()
            self._json({"error": str(exc)}, 500)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=8766)
    ap.add_argument("--host", default="127.0.0.1")
    args = ap.parse_args()
    print("loading everything.ndfbin ...", flush=True)
    store()  # preload
    httpd = ThreadingHTTPServer((args.host, args.port), Handler)
    print("table editor: http://%s:%d/" % (args.host, args.port), flush=True)
    print("edits file:  %s" % EDITS_PATH, flush=True)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        httpd.server_close()


if __name__ == "__main__":
    sys.exit(main())
