# Lesson 11 - Part 1: JSON basics
# Run: python lesson-11-json-yaml\01_json_basics.py

import json    # built-in module

# A Python dict...
server = {"name": "web-1", "cpu": 72.5, "running": True, "tags": ["prod", "web"], "owner": None}

# ...turned into a JSON STRING with json.dumps ("dump string")
text = json.dumps(server)
print(text)
print(type(text))                   # <class 'str'>
# Notice: True -> true, None -> null. JSON has its own spelling.

# Pretty-printed JSON, easier for humans to read
print(json.dumps(server, indent=2))

# A JSON string turned back into Python with json.loads ("load string")
api_reply = '{"status": "ok", "count": 3, "ready": false, "error": null}'
data = json.loads(api_reply)
print(data)                         # {'status': 'ok', 'count': 3, 'ready': False, 'error': None}
print(type(data), data["count"] + 1)

# Round trip: dict -> JSON text -> dict gives the same data back
print(json.loads(json.dumps(server)) == server)    # True
