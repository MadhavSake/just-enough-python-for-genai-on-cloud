# Lesson 14 - Exercise 2 solution: URL status checker
# Run: python lesson-14-web-apis\solutions\ex2_status_checker.py

import requests

URLS = [
    "https://jsonplaceholder.typicode.com/posts/1",
    "https://jsonplaceholder.typicode.com/posts/99999",
    "https://httpbin.org/status/500",
    "https://httpbin.org/delay/3",
    "http://127.0.0.1:9/",
]

def check(url: str) -> str:
    try:
        response = requests.get(url, timeout=2)
    except requests.Timeout:
        return "TIMEOUT"
    except requests.ConnectionError:
        return "CANNOT CONNECT"
    if response.ok:
        return f"UP ({response.status_code})"
    if response.status_code < 500:
        return f"CLIENT ERROR ({response.status_code})"
    return f"SERVER ERROR ({response.status_code})"

up = 0
for url in URLS:
    status = check(url)
    up += status.startswith("UP")
    print(f"{status:<18} {url}")
print(f"{up}/{len(URLS)} up")
