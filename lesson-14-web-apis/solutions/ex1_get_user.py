# Lesson 14 - Exercise 1 solution: Get a user from an API
# Run: python lesson-14-web-apis\solutions\ex1_get_user.py

import requests

response = requests.get("https://jsonplaceholder.typicode.com/users/1", timeout=10)
response.raise_for_status()
user = response.json()

print(f"Name    : {user['name']}")
print(f"Email   : {user['email']}")
print(f"City    : {user['address']['city']}")
print(f"Company : {user['company']['name']}")
print(f"Status  : {response.status_code} in {response.elapsed.total_seconds():.2f}s")
