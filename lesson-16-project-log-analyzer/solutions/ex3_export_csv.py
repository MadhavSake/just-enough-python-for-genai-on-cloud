# Lesson 16 - Exercise 3 solution: Export the top problems to CSV
# Run: python lesson-16-project-log-analyzer\solutions\ex3_export_csv.py

import csv
import sys
from pathlib import Path

PROJECT = Path(__file__).parent.parent
sys.path.insert(0, str(PROJECT))

from log_parser import read_logs
from log_stats import ProblemGroup, summarize

FIELDS = ["level", "count", "services", "pattern", "first_seen", "last_seen"]


def save_csv(groups: list[ProblemGroup], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        for g in groups:
            writer.writerow({"level": g.level, "count": g.count, "services": ";".join(g.services),
                             "pattern": g.pattern, "first_seen": g.first_seen, "last_seen": g.last_seen})


summary = summarize(read_logs(PROJECT / "sample_logs").entries, top=5)
path = PROJECT / "output" / "problems.csv"
save_csv(summary.top_problems, path)

# Read it back - the way a spreadsheet or another script would
with open(path, newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
print(f"Saved {len(rows)} rows to {path.parent.name}/{path.name}")
for row in rows:
    print(f"{row['level']:<9}{row['count']:>3}  {row['services']:<9} {row['pattern']}")
