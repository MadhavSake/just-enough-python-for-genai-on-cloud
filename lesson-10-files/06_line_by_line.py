# Lesson 10 - Part 6: Processing a file line by line
# Run: python lesson-10-files\06_line_by_line.py

from pathlib import Path

HERE = Path(__file__).parent
LOG = HERE / "sample_data" / "app.log"

# Reading line by line uses very little memory - it works even on a 10 GB log file.
level_counts = {}
errors_by_service = {}
total = 0

with open(LOG, encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if not line:                      # skip empty lines
            continue
        total += 1
        parts = line.split(" ", 4)        # date, time, level, service, message
        level, service = parts[2], parts[3]
        level_counts[level] = level_counts.get(level, 0) + 1
        if level == "ERROR":
            errors_by_service[service] = errors_by_service.get(service, 0) + 1

print(f"Lines read: {total}")
print("By level:", level_counts)
print("Errors by service:", errors_by_service)

# Write a summary file
summary = HERE / "output" / "log_summary.txt"
summary.parent.mkdir(exist_ok=True)
with open(summary, "w", encoding="utf-8") as f:
    f.write(f"Log file: {LOG.name}\n")
    f.write(f"Total lines: {total}\n")
    for level, count in sorted(level_counts.items()):
        f.write(f"{level}: {count}\n")
print("Summary written to", summary.name)
