# Lesson 10 - Exercise 3 solution: Error extractor
# Run: python lesson-10-files\solutions\ex3_error_extractor.py

from pathlib import Path

LESSON = Path(__file__).parent.parent
log_file = LESSON / "sample_data" / "app.log"
out_file = LESSON / "output" / "errors.log"
out_file.parent.mkdir(exist_ok=True)

errors = []
with open(log_file, encoding="utf-8") as f:
    for line in f:
        parts = line.strip().split(" ", 4)
        if len(parts) == 5 and parts[2] == "ERROR":
            errors.append(line)

with open(out_file, "w", encoding="utf-8") as f:
    f.writelines(errors)

print(f"Found {len(errors)} errors, saved to {out_file.name}")
for line in errors:
    parts = line.strip().split(" ", 4)
    print(f"  {parts[1]}  {parts[3]:<13} {parts[4]}")
