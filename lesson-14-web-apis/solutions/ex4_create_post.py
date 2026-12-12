# Lesson 14 - Exercise 4 solution: Create a post and inspect what was sent
# Run: python lesson-14-web-apis\solutions\ex4_create_post.py

import requests

post = {"title": "Weekly cost report", "body": "Total: $325.87", "userId": 3}

response = requests.post("https://jsonplaceholder.typicode.com/posts", json=post, timeout=10)
response.raise_for_status()
created = response.json()
print(f"{response.status_code} {response.reason} -> new post id {created['id']}")
print("Same title back:", created["title"] == post["title"])

echo = requests.post(
    "https://httpbin.org/post",
    json=post,
    headers={"User-Agent": "cost-reporter/2.0"},
    timeout=10,
).json()
print("Content-Type :", echo["headers"]["Content-Type"])
print("User-Agent   :", echo["headers"]["User-Agent"])
print("Body received:", echo["json"])
