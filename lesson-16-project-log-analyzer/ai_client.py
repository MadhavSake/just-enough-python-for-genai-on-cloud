r"""Step 5: a small AI client class - API key, timeout, retries and clear errors.

It is shaped like a real SDK client: create it once, then call its methods.
Run it alone: python lesson-16-project-log-analyzer\ai_client.py
"""

import time
from dataclasses import dataclass

import requests

RETRY_STATUSES = {429, 500, 502, 503, 504}     # "try again later" answers


class AIError(Exception):
    """The AI call failed and retrying will not help (or we gave up)."""


@dataclass
class AIReply:
    text: str
    input_tokens: int
    output_tokens: int


class AIClient:
    def __init__(self, base_url: str, api_key: str, model: str,
                 timeout: float = 10.0, max_retries: int = 3):
        if not api_key:
            raise AIError("no API key - set AI_API_KEY in your .env file")
        self.base_url = base_url.rstrip("/")
        self.model = model
        self.timeout = timeout
        self.max_retries = max_retries
        self.calls = 0                                  # HTTP requests made (retries count too)
        self.session = requests.Session()
        self.session.headers.update({"Authorization": f"Bearer {api_key}"})

    def chat(self, system: str, prompt: str) -> AIReply:
        body = {"model": self.model, "system": system,
                "messages": [{"role": "user", "content": prompt}]}
        for attempt in range(1, self.max_retries + 2):  # the first try + max_retries
            self.calls += 1
            try:
                response = self.session.post(f"{self.base_url}/v1/chat", json=body, timeout=self.timeout)
            except (requests.ConnectionError, requests.Timeout) as error:
                problem, wait = type(error).__name__, 2 ** (attempt - 1)
            else:
                if response.status_code == 200:
                    data = response.json()
                    return AIReply(data["output"]["text"],
                                   data["usage"]["input_tokens"], data["usage"]["output_tokens"])
                if response.status_code not in RETRY_STATUSES:
                    raise AIError(f"HTTP {response.status_code}: {response.text[:200]}")
                problem, wait = f"HTTP {response.status_code}", self._retry_after(response, attempt)

            if attempt > self.max_retries:
                break
            print(f"  AI busy ({problem}), retrying in {wait:g}s (retry {attempt}/{self.max_retries})")
            time.sleep(wait)
        raise AIError(f"gave up after {self.max_retries} retries ({problem})")

    @staticmethod
    def _retry_after(response: requests.Response, attempt: int) -> float:
        """Use the server's Retry-After header if it is a number, else back off: 1, 2, 4... s"""
        try:
            return float(response.headers["Retry-After"])
        except (KeyError, ValueError):
            return 2 ** (attempt - 1)

    def close(self) -> None:
        self.session.close()


if __name__ == "__main__":
    import mock_ai_server

    mock_ai_server.start_in_background()
    client = AIClient(mock_ai_server.BASE_URL, mock_ai_server.VALID_KEY, "demo-small", timeout=5)
    reply = client.chat("You are helpful.", "Payments gateway timeout after 30s")
    print(reply.text)
    print(f"tokens in/out: {reply.input_tokens}/{reply.output_tokens}, HTTP calls: {client.calls}")

    for label, url, key in [("wrong key", mock_ai_server.BASE_URL, "oops"),
                            ("server down", "http://127.0.0.1:9", "demo-key")]:
        bad = AIClient(url, key, "demo-small", timeout=1, max_retries=1)
        try:
            bad.chat("x", "y")
        except AIError as error:
            print(f"{label}: AIError: {error}")
    try:
        AIClient(mock_ai_server.BASE_URL, "", "demo-small")
    except AIError as error:
        print(f"no key: AIError: {error}")
