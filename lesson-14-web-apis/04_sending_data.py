# Lesson 14 - Part 4: Sending data with POST (and PUT, DELETE)
# Run: python lesson-14-web-apis\04_sending_data.py

import requests

# POST = "please create something / please process this".
# json= turns your dict into JSON AND sets the Content-Type header for you.
new_post = {"title": "Disk alert", "body": "web-1 disk is 92% full", "userId": 1}
response = requests.post("https://jsonplaceholder.typicode.com/posts", json=new_post, timeout=10)
print(response.status_code, response.reason)        # 201 Created
print("Created:", response.json())                  # the API gives it an id
# (JSONPlaceholder only pretends to save it - it's a practice API.)

# See exactly what was sent: httpbin.org/post echoes the request back
echo = requests.post("https://httpbin.org/post", json={"question": "Why is CPU high?"}, timeout=10).json()
print("Content-Type sent:", echo["headers"]["Content-Type"])
print("JSON received    :", echo["json"])

# The other common methods
updated = requests.put("https://jsonplaceholder.typicode.com/posts/1",
                       json={"id": 1, "title": "Disk alert (fixed)", "body": "done", "userId": 1}, timeout=10)
print("PUT   ->", updated.status_code, updated.json()["title"])
deleted = requests.delete("https://jsonplaceholder.typicode.com/posts/1", timeout=10)
print("DELETE->", deleted.status_code)
