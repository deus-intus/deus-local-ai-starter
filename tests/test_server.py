import io
import json
import unittest
from unittest.mock import patch
import server as starter


class _DummySocket:
    def makefile(self, *args, **kwargs):
        return io.BytesIO(b"")


class _TestHandler(starter.Handler):
    def __init__(self, method, path, body=None):
        self.command = method
        self.path = path
        self.request_version = "HTTP/1.1"
        self.client_address = ("127.0.0.1", 0)
        raw = json.dumps(body).encode("utf-8") if body is not None else b""
        self.headers = {
            "Content-Length": str(len(raw)),
            "Content-Type": "application/json",
        }
        self.rfile = io.BytesIO(raw)
        self.wfile = io.BytesIO()
        self.connection = _DummySocket()
        self.responses = []

    def send_response(self, code, message=None):
        self.responses.append(code)

    def send_header(self, keyword, value):
        pass

    def end_headers(self):
        pass


class TestLocalAIStarter(unittest.TestCase):
    def test_detect_backend_returns_none_when_empty(self):
        backends = [{"name": "Test", "type": "openai", "url": "http://127.0.0.1:9", "models_path": "/v1/models"}]
        self.assertIsNone(starter.detect_backend(backends=backends, timeout=0.1))

    def test_healthz_returns_ok(self):
        h = _TestHandler("GET", "/healthz")
        h.do_GET()
        self.assertEqual(h.responses, [200])
        self.assertEqual(json.loads(h.wfile.getvalue().decode("utf-8")), {"status": "ok"})

    def test_api_status_disconnected_when_no_backend(self):
        with patch.object(starter, "detect_backend", return_value=None):
            h = _TestHandler("GET", "/api/status")
            h.do_GET()
            self.assertEqual(h.responses, [200])
            self.assertEqual(
                json.loads(h.wfile.getvalue().decode("utf-8")),
                {"connected": False, "backend": None},
            )

    def test_api_chat_returns_503_when_no_backend(self):
        with patch.object(starter, "detect_backend", return_value=None):
            h = _TestHandler("POST", "/api/chat", {"messages": [{"role": "user", "content": "hi"}]})
            h.do_POST()
            self.assertEqual(h.responses, [503])


if __name__ == "__main__":
    unittest.main()
