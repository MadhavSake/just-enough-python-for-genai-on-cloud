"""mock_ai_server - a fake AI API that runs on YOUR computer (no internet, no cost).

  POST http://127.0.0.1:8766/v1/chat
  Header:  Authorization: Bearer demo-key
  Body:    {"model": "...", "system": "...", "messages": [{"role": "user", "content": "..."}]}

  200 -> {"output": {"text": "..."}, "usage": {"input_tokens": .., "output_tokens": ..}}
  400 -> the body is wrong      401 -> the API key is wrong
  503 -> the VERY FIRST request gets "model is warming up" (Retry-After: 1),
         like a real AI service that is busy - so you can see retries working.

It "reads" the log statistics by looking for known keywords - a real model
would reason about them. Later lessons swap this for Amazon Bedrock / Vertex AI.
Run it alone: python lesson-16-project-log-analyzer\\mock_ai_server.py
You don't need to understand how this file works inside - just use it.
"""

import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HOST, PORT = "127.0.0.1", 8766
BASE_URL = f"http://{HOST}:{PORT}"
VALID_KEY = "demo-key"

ADVICE = [
    ("oomkilled", "- A container was OOMKilled: its memory limit is too low or the app leaks memory. "
                  "Check its memory usage and raise the limit."),
    ("connection refused", "- The database refused connections: check that it is running and that "
                           "the network / firewall allows its port."),
    ("timeout", "- Timeouts spread from a slow service to the services that call it: "
                "fix the earliest timeout first, then add retries with backoff."),
    ("invalid token", "- Invalid tokens: check credential rotation and the client's configuration."),
    ("slow response", "- Slow responses: check slow database queries and add caching."),
]


def write_answer(prompt: str) -> str:
    lower = prompt.lower()
    lines = [advice for keyword, advice in ADVICE if keyword in lower][:3]
    if not lines:
        lines = ["- No known pattern found. Start with the first error in the time window."]
    return "Likely root causes:\n" + "\n".join(lines)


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
        try:
            length = int(self.headers.get("Content-Length", 0))
            body = json.loads(self.rfile.read(length))
            prompt = body["messages"][-1]["content"]
        except (ValueError, KeyError, IndexError, TypeError):
            return self._send(400, {"error": "body must be JSON with a 'messages' list"})
        with _Handler.lock:
            _Handler.request_count += 1
            first = _Handler.request_count == 1
        if first:
            return self._send(503, {"error": "model is warming up"}, {"Retry-After": "1"})
        text = write_answer(prompt)
        self._send(200, {
            "model": body.get("model", "mock-model"),
            "output": {"text": text},
            "usage": {"input_tokens": len(prompt) // 4, "output_tokens": len(text) // 4},
        })

    def log_message(self, *args):     # keep the terminal quiet
        pass


def start_in_background() -> ThreadingHTTPServer:
    """Start the server in a background thread. Raises OSError if the port is already in use."""
    server = ThreadingHTTPServer((HOST, PORT), _Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server


if __name__ == "__main__":
    print(f"Mock AI server running on {BASE_URL}  (press Ctrl+C to stop)")
    server = ThreadingHTTPServer((HOST, PORT), _Handler)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("Stopped.")
