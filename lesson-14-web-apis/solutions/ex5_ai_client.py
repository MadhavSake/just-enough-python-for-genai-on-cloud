# Lesson 14 - Exercise 5 solution: A small AI client with retries
# Run: python lesson-14-web-apis\solutions\ex5_ai_client.py

import sys
import time
from pathlib import Path

import requests

sys.path.insert(0, str(Path(__file__).parent.parent))   # so we can import mock_ai_server from the lesson folder
import mock_ai_server   # this import must come after the sys.path line above

mock_ai_server.start_in_background()
URL = f"{mock_ai_server.BASE_URL}/v1/chat"


def ask(question: str, api_key: str, attempts: int = 3) -> str:
    headers = {"Authorization": f"Bearer {api_key}"}
    payload = {"model": "mock-small", "messages": [{"role": "user", "content": question}]}
    for attempt in range(1, attempts + 1):
        response = requests.post(URL, json=payload, headers=headers, timeout=5)
        if response.status_code == 429:
            wait = float(response.headers.get("Retry-After", 1))
            print(f"  (rate limited, retry {attempt} in {wait:.0f}s)")
            time.sleep(wait)
            continue
        if response.status_code == 401:
            raise PermissionError("invalid API key")
        response.raise_for_status()
        return response.json()["output"]["text"]
    raise RuntimeError("rate limited too many times")


for question in ["My pod restarts, why?", "CPU is at 95%", "Tell me a joke", "How do I cut cost?"]:
    print(f"Q: {question}")
    print(f"A: {ask(question, 'demo-key')}")

try:
    ask("Disk full?", "bad-key")
except PermissionError as error:
    print("Bad key ->", error)
