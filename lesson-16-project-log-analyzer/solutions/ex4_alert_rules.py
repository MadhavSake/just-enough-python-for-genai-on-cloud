# Lesson 16 - Exercise 4 solution: Alert when a service has too many errors
# Run: python lesson-16-project-log-analyzer\solutions\ex4_alert_rules.py

import sys
from pathlib import Path

PROJECT = Path(__file__).parent.parent
sys.path.insert(0, str(PROJECT))

import yaml

from log_parser import LEVELS, read_logs

DEFAULT_RULES = """
alerts:
  max_error_rate: 0.48     # alert if more than 48% of a service's lines are ERROR or worse
  min_lines: 5             # ignore services with too few lines to judge
"""


def error_rates(entries) -> dict[str, tuple[int, int, float]]:
    """service -> (errors, total lines, error rate)"""
    totals: dict[str, int] = {}
    errors: dict[str, int] = {}
    for e in entries:
        totals[e.service] = totals.get(e.service, 0) + 1
        if e.severity() >= LEVELS.index("ERROR"):
            errors[e.service] = errors.get(e.service, 0) + 1
    return {s: (errors.get(s, 0), n, errors.get(s, 0) / n) for s, n in sorted(totals.items())}


rules = yaml.safe_load(DEFAULT_RULES)["alerts"]
limit, min_lines = float(rules["max_error_rate"]), int(rules["min_lines"])
alerts = 0
for service, (errs, total, rate) in error_rates(read_logs(PROJECT / "sample_logs").entries).items():
    if total < min_lines:
        status = "not enough data"
    elif rate > limit:
        status, alerts = "ALERT", alerts + 1
    else:
        status = "ok"
    print(f"{service:<9} {errs:>2}/{total:<3} errors = {rate:>4.0%}  {status}")
print(f"{alerts} alert(s) above {limit:.0%}")
