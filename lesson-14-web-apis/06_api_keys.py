# Lesson 14 - Part 6: API keys, Bearer tokens and Sessions
# Run: python lesson-14-web-apis\06_api_keys.py

import os

import requests

# Most APIs need a key to know WHO is calling (and who to bill).
# Never write the key in your code - read it from the environment (Lesson 13).
api_key = os.getenv("DEMO_API_KEY", "my-demo-token-1234")

# The most common way to send it: an Authorization header with "Bearer <key>"
headers = {"Authorization": f"Bearer {api_key}"}

# httpbin.org/bearer checks that a Bearer token was sent
good = requests.get("https://httpbin.org/bearer", headers=headers, timeout=10)
print("With key   :", good.status_code, good.json())

missing = requests.get("https://httpbin.org/bearer", timeout=10)
print("Without key:", missing.status_code, missing.reason)     # 401 Unauthorized

# A Session remembers headers (and reuses the connection - faster for many calls)
session = requests.Session()
session.headers.update({"Authorization": f"Bearer {api_key}", "User-Agent": "lesson-14/1.0"})
for _ in range(2):
    r = session.get("https://httpbin.org/bearer", timeout=10)
    print("Session call:", r.status_code)

# Never print a full key. Show only the end if you must.
print("Using key ending in:", api_key[-4:])
