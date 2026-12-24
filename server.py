#!/usr/bin/env python3
import json
import urllib.request
from http.server import HTTPServer, SimpleHTTPRequestHandler

PORT = 8787

BACKENDS = [
    {"name": "Ollama", "type": "ollama", "url": "http://127.0.0.1:11434", "models_path": "/api/tags"},
    {"name": "oMLX", "type": "openai", "url": "http://127.0.0.1:8000", "models_path": "/v1/models"},
    {"name": "LM Studio", "type": "openai", "url": "http://127.0.0.1:1234", "models_path": "/v1/models"},
    {"name": "Jan", "type": "openai", "url": "http://127.0.0.1:1337", "models_path": "/v1/models"},
]


def detect_backend(backends=BACKENDS, timeout=1.5):
    for b in backends:
        try:
            with urllib.request.urlopen(b["url"] + b["models_path"], timeout=timeout) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                models = (
                    [m["name"] for m in data.get("models", [])]
                    if b["type"] == "ollama"
                    else [m["id"] for m in data.get("data", [])]
                )
                if models:
                    return {**b, "models": models}
        except Exception:
            continue
    return None


class Handler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/healthz":
            self._json(200, {"status": "ok"})
            return
        if self.path == "/api/status":
            b = detect_backend()
            self._json(200, {"connected": bool(b), "backend": b})
            return
        if self.path == "/":
            self.path = "/index.html"
        return super().do_GET()

    def do_POST(self):
        if self.path != "/api/chat":
            self.send_error(404)
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            self._json(400, {"error": "Invalid Content-Length"})
            return
        if length <= 0 or length > 2_000_000:
            self._json(400, {"error": "Invalid request size"})
            return
        try:
            body = json.loads(self.rfile.read(length).decode("utf-8"))
        except Exception:
            self._json(400, {"error": "Invalid JSON body"})
            return

        b = detect_backend()
        if not b:
            self._json(503, {"error": "No local AI backend running on localhost."})
            return

        models = b.get("models") or []
        model = body.get("model") or (models[0] if models else "")
        messages = body.get("messages") or []
        if not model or not isinstance(messages, list):
            self._json(400, {"error": "Missing model or messages"})
            return

        endpoint = f"{b['url']}/api/chat" if b["type"] == "ollama" else f"{b['url']}/v1/chat/completions"
        payload = json.dumps({"model": model, "messages": messages, "stream": False}).encode("utf-8")
        req = urllib.request.Request(endpoint, data=payload, headers={"Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=120) as resp:
                out = json.loads(resp.read().decode("utf-8"))
            reply = (
                out.get("message", {}).get("content", "")
                if b["type"] == "ollama"
                else out["choices"][0]["message"]["content"]
            )
            self._json(200, {"reply": reply, "model": model, "backend": b["name"]})
        except Exception:
            self._json(502, {"error": "Upstream local AI backend request failed."})

    def _json(self, code, data):
        raw = json.dumps(data).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)


if __name__ == "__main__":
    print(f"Serving Deus Local AI Starter at http://127.0.0.1:{PORT}")
    HTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
