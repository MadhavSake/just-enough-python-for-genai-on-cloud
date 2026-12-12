# Lesson 07 - Exercise 3 solution: Log level counter
# Run: python lesson-07-dicts-sets\solutions\ex3_log_level_counter.py

logs = [
    "10:00:01 INFO server started",
    "10:00:04 ERROR database timeout",
    "10:00:07 INFO request ok",
    "10:00:09 WARNING slow response",
    "10:00:12 ERROR disk full",
    "10:00:15 ERROR database timeout",
    "10:00:20 INFO request ok",
    "10:00:25 ERROR disk full",
]

counts = {}
for line in logs:
    level = line.split(" ")[1]
    counts[level] = counts.get(level, 0) + 1

print("Counts:", counts)
for level in sorted(counts, key=counts.get, reverse=True):
    print(f"{level:<8} {counts[level]}")
print(f"Most common: {max(counts, key=counts.get)}")
