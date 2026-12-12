# Lesson 14 - Part 5: Timeouts and retries
# Run: python lesson-14-web-apis\05_timeouts_and_retries.py

import time

import requests

# --- Always set a timeout. Without one, a stuck server can freeze your program forever. ---
# httpbin.org/delay/3 waits 3 seconds before answering. We only wait 1.
try:
    requests.get("https://httpbin.org/delay/3", timeout=1)
except requests.Timeout:
    print("Timed out after 1 second - the program did not freeze")

# --- A server that doesn't exist ---
try:
    requests.get("http://127.0.0.1:9", timeout=2)          # nothing is listening here
except requests.ConnectionError:
    print("Could not connect - is the server running?")

# --- Retry only problems that can go away by themselves ---
RETRY_STATUS = {429, 500, 502, 503, 504}

def get_with_retry(url: str, attempts: int = 3) -> requests.Response:
    delay = 0.5
    for attempt in range(1, attempts + 1):
        try:
            response = requests.get(url, timeout=5)
            if response.status_code not in RETRY_STATUS:
                return response                          # success, or an error not worth retrying
            reason = f"status {response.status_code}"
        except (requests.Timeout, requests.ConnectionError) as error:
            reason = type(error).__name__
        if attempt == attempts:
            raise RuntimeError(f"gave up after {attempts} attempts ({reason})")
        print(f"  attempt {attempt}: {reason}, retrying in {delay}s")
        time.sleep(delay)
        delay *= 2

print("Calling a healthy URL:")
print("  ->", get_with_retry("https://httpbin.org/status/200").status_code)
print("Calling a URL that always returns 503:")
try:
    get_with_retry("https://httpbin.org/status/503")
except RuntimeError as error:
    print("  ->", error)
