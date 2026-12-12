# Lesson 07 - Part 3: Looping over dictionaries
# Run: python lesson-07-dicts-sets\03_looping_dicts.py

costs = {"ec2": 310.5, "s3": 45.2, "rds": 198.0}

print(list(costs.keys()))      # ['ec2', 's3', 'rds']
print(list(costs.values()))    # [310.5, 45.2, 198.0]
print(list(costs.items()))     # [('ec2', 310.5), ('s3', 45.2), ('rds', 198.0)]

# Loop over keys (this is what a plain loop gives you)
for service in costs:
    print(service)

# Loop over keys AND values together - the most common way
for service, cost in costs.items():
    print(f"{service:<4} ${cost:>7.2f}")

print(f"Total: ${sum(costs.values()):.2f}")

# --- Counting with a dictionary ---
levels = ["INFO", "ERROR", "INFO", "WARNING", "ERROR", "ERROR"]
counts = {}
for level in levels:
    counts[level] = counts.get(level, 0) + 1   # start at 0 if the key is new
print(counts)                  # {'INFO': 2, 'ERROR': 3, 'WARNING': 1}
