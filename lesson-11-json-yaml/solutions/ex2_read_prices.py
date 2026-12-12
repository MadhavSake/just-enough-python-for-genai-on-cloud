# Lesson 11 - Exercise 2 solution: Read the price catalog
# Run: python lesson-11-json-yaml\solutions\ex2_read_prices.py

import json
from pathlib import Path

path = Path(__file__).parent.parent / "sample_data" / "prices.json"
with open(path, encoding="utf-8") as f:
    prices = json.load(f)

instances = prices["instances"]
cheapest = min(instances, key=lambda t: instances[t]["price_per_hour"])
priciest = max(instances, key=lambda t: instances[t]["price_per_hour"])
hours = prices["hours_per_month"]

print(f"Types in catalog : {len(instances)}")
print(f"Cheapest         : {cheapest} (${instances[cheapest]['price_per_hour'] * hours:.2f}/month)")
print(f"Most expensive   : {priciest} (${instances[priciest]['price_per_hour'] * hours:.2f}/month)")
print(f"With 8 GB RAM    : {[t for t, s in instances.items() if s['memory_gb'] == 8]}")
