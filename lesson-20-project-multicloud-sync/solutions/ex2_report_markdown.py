# Lesson 20 - Exercise 2 solution: Turn output/sync-report.json into a Markdown report
# Run: python lesson-20-project-multicloud-sync\solutions\ex2_report_markdown.py   (run main.py first)

import json

from _setup import PROJECT

source = PROJECT / "output" / "sync-report.json"
if not source.exists():
    raise SystemExit("No report yet - run main.py first.")
report = json.loads(source.read_text(encoding="utf-8"))

lines = [f"# Sync report - {report['time_utc']}", "",
         f"Mode: **{'applied' if report['applied'] else 'dry run'}**", "",
         "| Target | Status | New | Changed | Deleted | Unchanged | Uploaded |",
         "|---|---|---:|---:|---:|---:|---:|"]
for t in report["targets"]:
    if t["status"] == "failed":
        lines.append(f"| {t['target']} | ❌ failed | | | | | |")
        continue
    lines.append(f"| {t['target']} | {t['status']} | {len(t['new'])} | {len(t['changed'])} | "
                 f"{len(t['deleted'])} | {t['unchanged']} | {t['bytes_uploaded']} B |")
failures = [t for t in report["targets"] if t["status"] == "failed"]
if failures:
    lines += ["", "## Failures", ""] + [f"- **{t['target']}**: `{t['error'][:150]}`" for t in failures]

target = source.with_suffix(".md")
target.write_text("\n".join(lines) + "\n", encoding="utf-8")
print("\n".join(lines))
print(f"\nSaved: output/{target.name}")
