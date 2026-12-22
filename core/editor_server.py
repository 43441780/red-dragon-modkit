"""Local web UI for the unit editor (stdlib only, no dependencies).

    python core\\editor_server.py                 # http://127.0.0.1:8765/
    python core\\editor_server.py --port 9000

Routes:
    GET  /                -> docs/editor/index.html
    GET  /api/project     -> project JSON
    POST /api/project     -> save project JSON (body = whole project)
    POST /api/import      -> {"name": "Unit_T34_85M"} import from NDF
    POST /api/check       -> {"errors": [...], "warnings": [...]}
    GET  /api/status      -> {"units": N, "modules": N, "external": N}

The server binds to 127.0.0.1 only; it is a local editing tool.
"""
import argparse
import json
import os
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import unit_model as UM

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROJECT = os.path.join(ROOT, "data", "editor", "project.json")
INDEX = os.path.join(ROOT, "docs", "editor", "index.html")

_lock = threading.Lock()
_model = None
_project = None


def project():
    global _project
    if _project is None:
        _project = UM.Project.load(PROJECT)
    return _project


def save(p):
    global _project
    p.save(PROJECT)
    _project = p


def ndf_model():
    global _model
    if _model is None:
        _model = UM.E.Model(UM.DEFAULT_DB)
    return _model


class Handler(BaseHTTPRequestHandler):
    server_version = "UnitEditor/1.0"

    def log_message(self, fmt, *args):
        pass  # quiet

    def _send(self, code, body=b"", ctype="application/json; charset=utf-8"):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        if body:
            self.wfile.write(body)

    def _json(self, obj, code=200):
        self._send(code, json.dumps(obj, ensure_ascii=False).encode("utf-8"))

    def _body(self):
        n = int(self.headers.get("Content-Length") or 0)
        if not n:
            return {}
        raw = self.rfile.read(n)
        try:
            return json.loads(raw.decode("utf-8"))
        except ValueError:
            return {}

    def do_GET(self):
        path = self.path.split("?")[0]
        try:
            if path in ("/", "/index.html"):
                if not os.path.exists(INDEX):
                    return self._send(500, b"index.html missing", "text/plain")
                self._send(200, open(INDEX, "rb").read(), "text/html; charset=utf-8")
            elif path == "/api/project":
                with _lock:
                    self._json(project().to_json())
            elif path == "/api/status":
                with _lock:
                    p = project()
                    self._json({"units": len(p.units), "modules": len(p.modules),
                                "external": len(p.external)})
            elif path == "/api/classes":
                self._json(json.load(open(UM.SCHEMA_CLASSES, encoding="utf-8"))
                           if os.path.exists(UM.SCHEMA_CLASSES) else [])
            else:
                self._send(404, b"not found", "text/plain")
        except Exception as exc:  # noqa: BLE001
            self._json({"error": str(exc)}, 500)

    def do_POST(self):
        path = self.path.split("?")[0]
        try:
            data = self._body()
            if path == "/api/project":
                with _lock:
                    p = UM.Project(data)
                    save(p)
                    self._json({"ok": True, "units": len(p.units),
                                "modules": len(p.modules)})
            elif path == "/api/import":
                name = (data.get("name") or "").strip()
                if not name:
                    return self._json({"error": "missing name"}, 400)
                with _lock:
                    t0 = time.time()
                    p = UM.import_unit(ndf_model(), name, project())[0]
                    save(p)
                    self._json({"ok": True, "seconds": round(time.time() - t0, 2),
                                "units": len(p.units), "modules": len(p.modules)})
            elif path == "/api/check":
                with _lock:
                    errors, warnings = UM.validate(project(), UM.load_schema())
                    self._json({"errors": errors, "warnings": warnings})
            else:
                self._send(404, b"not found", "text/plain")
        except Exception as exc:  # noqa: BLE001
            import traceback
            traceback.print_exc()
            self._json({"error": str(exc)}, 500)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=8765)
    ap.add_argument("--host", default="127.0.0.1")
    args = ap.parse_args()
    httpd = ThreadingHTTPServer((args.host, args.port), Handler)
    print("unit editor: http://%s:%d/" % (args.host, args.port))
    print("project:    %s" % PROJECT)
    print("Ctrl+C to stop")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        httpd.server_close()


if __name__ == "__main__":
    sys.exit(main())
