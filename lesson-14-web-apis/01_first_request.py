# Lesson 14 - Part 1: Your first API request
# Run: python lesson-14-web-apis\01_first_request.py
# Needs: pip install requests   (and an internet connection)

import requests

# GET = "please give me this data". JSONPlaceholder is a free fake API for practice.
response = requests.get("https://jsonplaceholder.typicode.com/todos/1", timeout=10)

print("Status code :", response.status_code)       # 200 = OK
print("OK?         :", response.ok)                # True for codes below 400
print("Content type:", response.headers["Content-Type"])
print("Raw text    :", response.text[:60].replace("\n", " "), "...")

# .json() turns the JSON text into a Python dict (Lesson 11) - in one step
todo = response.json()
print("As a dict   :", todo)
print(f"Todo #{todo['id']}: {todo['title']!r} - done: {todo['completed']}")
