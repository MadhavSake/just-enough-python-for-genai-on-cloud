# Lesson 16 - Exercise 1 solution: Problems per hour
# Run: python lesson-16-project-log-analyzer\solutions\ex1_problems_per_hour.py

import sys
from pathlib import Path

PROJECT = Path(__file__).parent.parent
sys.path.insert(0, str(PROJECT))          # so we can import the project's modules

from log_parser import LEVELS, read_logs


def problems_per_hour(entries, min_level="WARNING") -> dict[str, int]:
    min_rank = LEVELS.index(min_level)
    counts: dict[str, int] = {}
    for entry in entries:
        if entry.severity() >= min_rank:
            hour = entry.timestamp[:13] + ":00"        # "2026-12-01 09:10:03" -> "2026-12-01 09:00"
            counts[hour] = counts.get(hour, 0) + 1
    return dict(sorted(counts.items()))


result = read_logs(PROJECT / "sample_logs")
for hour, count in problems_per_hour(result.entries).items():
    print(f"{hour}  {'#' * count:<10} {count}")
