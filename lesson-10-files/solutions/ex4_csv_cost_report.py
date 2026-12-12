# Lesson 10 - Exercise 4 solution: CSV cost report
# Run: python lesson-10-files\solutions\ex4_csv_cost_report.py

import csv
from pathlib import Path

LESSON = Path(__file__).parent.parent
HOURS = 730

with open(LESSON / "sample_data" / "servers.csv", newline="", encoding="utf-8") as f:
    servers = list(csv.DictReader(f))

for s in servers:
    s["monthly_cost"] = round(float(s["cost_per_hour"]) * HOURS, 2)   # add a new column

out = LESSON / "output" / "cost_report.csv"
out.parent.mkdir(exist_ok=True)
with open(out, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=list(servers[0].keys()))
    writer.writeheader()
    writer.writerows(servers)

total = sum(s["monthly_cost"] for s in servers)
priciest = max(servers, key=lambda s: s["monthly_cost"])
print(f"Servers        : {len(servers)}")
print(f"Total monthly  : ${total:,.2f}")
print(f"Most expensive : {priciest['name']} (${priciest['monthly_cost']:,.2f})")
print(f"Saved          : {out.name}")
