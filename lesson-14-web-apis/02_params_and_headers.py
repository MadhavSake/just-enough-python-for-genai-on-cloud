# Lesson 14 - Part 2: Query parameters and headers
# Run: python lesson-14-web-apis\02_params_and_headers.py

import requests

# --- Query parameters: filters added to the URL after "?" ---
# Let requests build the URL for you with params= (it handles spaces and symbols).
response = requests.get(
    "https://jsonplaceholder.typicode.com/posts",
    params={"userId": 2},
    timeout=10,
)
print("Final URL:", response.url)                  # ...posts?userId=2
posts = response.json()                            # a LIST of dicts
print(f"User 2 has {len(posts)} posts. First title: {posts[0]['title']!r}")

# --- Headers: extra information sent WITH the request ---
# httpbin.org/get echoes back everything you send, so we can see it.
response = requests.get(
    "https://httpbin.org/get",
    params={"region": "ap-south-1", "env": "prod env"},       # note the space
    headers={"User-Agent": "cost-checker/1.0", "X-Team": "platform"},
    timeout=10,
)
echo = response.json()
print("URL sent    :", echo["url"])                # the space became "+"
print("Params seen :", echo["args"])
print("User-Agent  :", echo["headers"]["User-Agent"])
print("X-Team      :", echo["headers"]["X-Team"])
