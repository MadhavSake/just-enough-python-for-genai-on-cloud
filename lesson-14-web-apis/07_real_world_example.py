# Lesson 14 - Part 7: Real-world example - a robust AI API client
# Run: python lesson-14-web-apis\07_real_world_example.py
#
# This file starts the local mock AI server for you (mock_ai_server.py),
# so it works without internet and costs nothing.

import os
import time

import requests

import mock_ai_server

mock_ai_server.start_in_background()

BASE_URL = mock_ai_server.BASE_URL
API_KEY = os.getenv("AI_API_KEY", "demo-key")       # in real life: from .env, never in code
MAX_ATTEMPTS = 3


class AIError(Exception):
    """The AI request failed and retrying won't help."""


session = requests.Session()
session.headers.update({"Authorization": f"Bearer {API_KEY}"})


def ask(question: str, model: str = "mock-small") -> dict:
    payload = {"model": model, "messages": [{"role": "user", "content": question}]}
    for attempt in range(1, MAX_ATTEMPTS + 1):
        try:
            response = session.post(f"{BASE_URL}/v1/chat", json=payload, timeout=(3, 10))
        except (requests.Timeout, requests.ConnectionError) as error:
            if attempt == MAX_ATTEMPTS:
                raise AIError(f"network problem: {type(error).__name__}") from None
            time.sleep(1)
            continue
        if response.status_code == 429:                          # rate limited: wait and retry
            wait = float(response.headers.get("Retry-After", 1))
            print(f"    429 rate limit, waiting {wait:.0f}s (attempt {attempt})")
            time.sleep(wait)
            continue
        if response.status_code == 401:
            raise AIError("API key rejected - check AI_API_KEY")
        response.raise_for_status()                               # any other 4xx/5xx
        return response.json()
    raise AIError(f"still rate limited after {MAX_ATTEMPTS} attempts")


print("Health check:", session.get(f"{BASE_URL}/health", timeout=3).json())

questions = ["Why does my pod keep restarting?", "Why is CPU so high?",
             "How can I reduce cloud cost?", "Why is the disk full?"]
total_in = total_out = 0
for q in questions:
    print(f"Q: {q}")
    try:
        result = ask(q)
    except (AIError, requests.HTTPError) as error:
        print(f"    FAILED: {error}")
        continue
    print(f"    A: {result['output']['text']}")
    total_in += result["usage"]["input_tokens"]
    total_out += result["usage"]["output_tokens"]

print(f"\nTokens used: {total_in} in / {total_out} out")

# What happens with a wrong key?
session.headers["Authorization"] = "Bearer wrong-key"
try:
    ask("Why is CPU high?")
except AIError as error:
    print("With a wrong key:", error)
