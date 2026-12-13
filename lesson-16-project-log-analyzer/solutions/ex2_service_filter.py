# Lesson 16 - Exercise 2 solution: Analyse only some services
# Run: python lesson-16-project-log-analyzer\solutions\ex2_service_filter.py

import sys
from pathlib import Path

PROJECT = Path(__file__).parent.parent
sys.path.insert(0, str(PROJECT))

from log_parser import LogEntry, read_logs
from log_stats import summarize


def only_services(entries: list[LogEntry], services: list[str]) -> list[LogEntry]:
    wanted = {name.lower() for name in services}
    return [e for e in entries if e.service.lower() in wanted]


result = read_logs(PROJECT / "sample_logs")
for services in (["payments", "worker"], ["API"]):
    chosen = only_services(result.entries, services)
    summary = summarize(chosen, "ERROR", top=2)
    print(f"{services}: {len(chosen)} entries, {summary.problem_count} errors")
    for g in summary.top_problems:
        print(f"  [{g.level} x{g.count}] {g.pattern}")
