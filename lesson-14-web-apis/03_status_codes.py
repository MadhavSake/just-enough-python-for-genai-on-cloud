# Lesson 14 - Part 3: Status codes and raise_for_status()
# Run: python lesson-14-web-apis\03_status_codes.py

import requests

# httpbin.org/status/<code> answers with whatever status code you ask for
for code in [200, 201, 404, 429, 500]:
    response = requests.get(f"https://httpbin.org/status/{code}", timeout=10)
    print(f"{response.status_code}  ok={response.ok!s:<5}  {response.reason}")

# requests does NOT raise an error for 404 or 500 by itself.
# raise_for_status() raises requests.HTTPError for any 4xx or 5xx code.
for url in ["https://jsonplaceholder.typicode.com/users/1",
            "https://jsonplaceholder.typicode.com/users/9999"]:
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        print("Found user:", response.json()["name"])
    except requests.HTTPError as error:
        print("HTTP error:", error.response.status_code, "for", url.split("/")[-1])
