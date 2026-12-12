# Lesson 14 - Exercise 3 solution: Todo report for one user
# Run: python lesson-14-web-apis\solutions\ex3_todo_report.py

import requests

USER_ID = 1
response = requests.get("https://jsonplaceholder.typicode.com/todos",
                        params={"userId": USER_ID}, timeout=10)
response.raise_for_status()
todos = response.json()

done = [t for t in todos if t["completed"]]
pending = [t for t in todos if not t["completed"]]

print(f"User {USER_ID}: {len(todos)} todos")
print(f"Done    : {len(done)} ({len(done) / len(todos):.0%})")
print(f"Pending : {len(pending)}")
print("First 3 pending:")
for t in pending[:3]:
    print(f"  - #{t['id']} {t['title']}")
