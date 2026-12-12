# Lesson 10 - Part 5: CSV files (tables)
# Run: python lesson-10-files\05_csv_files.py

import csv                      # built-in module for CSV files
from pathlib import Path

HERE = Path(__file__).parent
OUTPUT = HERE / "output"
OUTPUT.mkdir(exist_ok=True)

# --- Read a CSV: DictReader turns each row into a dict, using the header as keys ---
with open(HERE / "sample_data" / "servers.csv", newline="", encoding="utf-8") as f:
    servers = list(csv.DictReader(f))

print(servers[0])               # every value is TEXT!
for s in servers:
    cpu = float(s["cpu_percent"])            # convert before comparing
    flag = "  <- busy" if cpu > 90 else ""
    print(f"{s['name']:<8} {s['region']:<11} {cpu:>5}%{flag}")

# --- Write a CSV: DictWriter writes dicts as rows ---
report = []
for s in servers:
    monthly = float(s["cost_per_hour"]) * 730
    report.append({"name": s["name"], "env": s["env"], "monthly_cost": f"{monthly:.2f}"})

with open(OUTPUT / "monthly_costs.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["name", "env", "monthly_cost"])
    writer.writeheader()        # first row: the column names
    writer.writerows(report)

print((OUTPUT / "monthly_costs.csv").read_text(encoding="utf-8"))
# newline="" is required for csv files, otherwise Windows adds empty lines between rows.
