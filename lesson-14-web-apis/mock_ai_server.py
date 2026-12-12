"""mock_ai_server - a tiny fake AI API that runs on YOUR computer (no internet, no cost).

It behaves like a real AI chat API:
  POST http://127.0.0.1:8765/v1/chat
  Header:  Authorization: Bearer demo-key
  Body:    {"model": "...", "messages": [{"role": "user", "content": "..."}]}

  200 -> {"output": {"text": "..."}, "usage": {"input_tokens": .., "output_tokens": ..}}
  400 -> the request body is wrong
  401 -> the API key is missing or wrong
  429 -> "too many requests": every 3rd request is rejected (header Retry-After: 1)

Run it on its own:   python lesson-14-web-apis\\mock_ai_server.py
Or import it and call start_in_background() (lesson files do this for you).
You don't need to understand how this file works inside - just use it.
"""

import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HOST, PORT = "127.0.0.1", 8765
BASE_URL = f"http://{HOST}:{PORT}"
VALID_KEY = "demo-key"

ANSWERS = {
    "pod": "The pod is probably out of memory. Check it with: kubectl describe pod.",
    "cpu": "High CPU usually means more traffic. Add replicas or a larger instance.",
    "disk": "The disk is full of old logs. Set up log rotation.",
    "cost": "Stop idle dev servers at night and use smaller instance types.",
}


class _Handler(BaseHTTPRequestHandler):
    request_count = 0
    lock = threading.Lock()

    def _send(self, status, body, headers=None):
        data = json.dumps(body).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        for key, value in (headers or {}).items():
            self.send_header(key, value)
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path == "/health":
            self._send(200, {"status": "ok"})
        else:
            self._send(404, {"error": "not found"})

    def do_POST(self):
        if self.path != "/v1/chat":
            return self._send(404, {"error": "not found"})
        if self.headers.get("Authorization") != f"Bearer {VALID_KEY}":
            return self._send(401, {"error": "invalid or missing API key"})
        with _Handler.lock:
            _Handler.request_count += 1
            count = _Handler.request_count
        if count % 3 == 0:
            return self._send(429, {"error": "rate limit exceeded, slow down"}, {"Retry-After": "1"})
        try:
            length = int(self.headers.get("Content-Length", 0))
            body = json.loads(self.rfile.read(length))
            question = body["messages"][-1]["content"]
        except (ValueError, KeyError, IndexError, TypeError):
            return self._send(400, {"error": "body must be JSON with a 'messages' list"})
        text = next((a for k, a in ANSWERS.items() if k in question.lower()),
                    "I don't know yet. Try asking about pods, CPU, disk or cost.")
        self._send(200, {
            "model": body.get("model", "mock-model"),
            "output": {"text": text},
            "usage": {"input_tokens": len(question.split()) + 10, "output_tokens": len(text.split())},
        })

    def log_message(self, *args):     # keep the terminal quiet
        pass


def start_in_background() -> ThreadingHTTPServer:
    """Start the server in a background thread (it stops when your program ends)."""
    server = ThreadingHTTPServer((HOST, PORT), _Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server


if __name__ == "__main__":
    print(f"Mock AI server running on {BASE_URL}  (press Ctrl + C to stop)")
    ThreadingHTTPServer((HOST, PORT), _Handler).serve_forever()
