"""網頁介面 / Web UI:  python web.py  →  http://127.0.0.1:8765
只在本機開，不對外。Binds to localhost only."""
import argparse, importlib, json, sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from theater.brain import get_brain
from run import AGENTS

ROOT = Path(__file__).parent / "web"


class H(BaseHTTPRequestHandler):
    brain_name = None

    def _send(self, code, body, ctype):
        self.send_response(code); self.send_header("Content-Type", ctype); self.end_headers(); self.wfile.write(body)

    def do_GET(self):
        if self.path.startswith("/api/run/"):
            name = self.path.rsplit("/", 1)[1].split("?")[0]
            if name not in AGENTS:
                return self._send(404, b'{"error":"unknown agent"}', "application/json")
            try:
                brain = get_brain(self.brain_name)
                res = importlib.import_module(f"agents.{name}.agent").run(brain)
                body = {"agent": name, "brain": brain.name, "result": res}
            except Exception as e:
                body = {"agent": name, "error": str(e)}
            return self._send(200, json.dumps(body, ensure_ascii=False).encode(), "application/json; charset=utf-8")
        path = self.path.split("?")[0].lstrip("/") or "index.html"
        f = (ROOT / path).resolve()
        if f.is_file() and ROOT.resolve() in f.parents:
            ct = "text/html; charset=utf-8" if f.suffix == ".html" else "text/plain; charset=utf-8"
            return self._send(200, f.read_bytes(), ct)
        self._send(404, b"not found", "text/plain")

    def log_message(self, *a):
        pass


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--brain"); p.add_argument("--port", type=int, default=8765)
    a = p.parse_args(); H.brain_name = a.brain
    sys.stdout.reconfigure(encoding="utf-8")
    print(f"AI Theater Agents → http://127.0.0.1:{a.port}")
    ThreadingHTTPServer(("127.0.0.1", a.port), H).serve_forever()
