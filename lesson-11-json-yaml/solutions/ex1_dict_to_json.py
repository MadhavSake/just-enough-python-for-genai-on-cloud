# Lesson 11 - Exercise 1 solution: Dict to JSON and back
# Run: python lesson-11-json-yaml\solutions\ex1_dict_to_json.py

import json
from pathlib import Path

OUTPUT = Path(__file__).parent.parent / "output"
OUTPUT.mkdir(exist_ok=True)

server = {"name": "web-1", "region": "ap-south-1", "cpu": 72.5, "running": True, "owner": None}

text = json.dumps(server, indent=2)
print(text)

back = json.loads(text)
print("Same after round trip:", back == server)

with open(OUTPUT / "server.json", "w", encoding="utf-8") as f:
    json.dump(server, f, indent=2)
print("Saved server.json")
