# Lesson 11 - Part 2: Reading and writing JSON files
# Run: python lesson-11-json-yaml\02_json_files.py

import json
from pathlib import Path

HERE = Path(__file__).parent
OUTPUT = HERE / "output"
OUTPUT.mkdir(exist_ok=True)

# --- Read a JSON file: json.load (no "s") takes an open FILE ---
with open(HERE / "sample_data" / "prices.json", encoding="utf-8") as f:
    prices = json.load(f)

print(prices["note"])
print("Types available:", list(prices["instances"]))
print("m5.large costs", prices["instances"]["m5.large"]["price_per_hour"], "per hour")

# --- Write a JSON file: json.dump (no "s") writes to an open FILE ---
inventory = [
    {"name": "web-1", "type": "t3.medium", "env": "prod"},
    {"name": "db-1", "type": "m5.large", "env": "prod"},
]
with open(OUTPUT / "inventory.json", "w", encoding="utf-8") as f:
    json.dump(inventory, f, indent=2)
print("Saved inventory.json")

# Non-English text: ensure_ascii=False keeps it readable
note = {"message": "सर्वर चालू है", "emoji": "✅"}
print(json.dumps(note))                         # escaped: "स..."
print(json.dumps(note, ensure_ascii=False))     # readable: "सर्वर चालू है"

# Quick shortcut with pathlib
(OUTPUT / "note.json").write_text(json.dumps(note, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.loads((OUTPUT / "note.json").read_text(encoding="utf-8"))["message"])
