# Lesson 06 - Part 6: enumerate, zip, list comprehensions, nested loops
# Run: python lesson-06-loops\06_loop_tools.py

servers = ["web-1", "web-2", "db-1"]
cpu_values = [45, 92, 78]

# --- enumerate: get the position AND the item ---
for i, server in enumerate(servers, start=1):
    print(f"{i}. {server}")

# --- zip: loop over two lists side by side ---
for server, cpu in zip(servers, cpu_values):
    print(f"{server}: {cpu}%")

# --- List comprehension: build a list in ONE line ---
# Long way:
upper_names = []
for s in servers:
    upper_names.append(s.upper())
# Short way (same result):
upper_names = [s.upper() for s in servers]
print(upper_names)                          # ['WEB-1', 'WEB-2', 'DB-1']

# With a condition:
high = [cpu for cpu in cpu_values if cpu > 50]
print(high)                                 # [92, 78]

# Convert text to numbers in one line:
ports = [int(p) for p in "22,80,443".split(",")]
print(ports)                                # [22, 80, 443]

# --- Nested loops: a loop inside a loop ---
envs = ["dev", "prod"]
apps = ["api", "web"]
for env in envs:
    for app in apps:
        print(f"{env}-{app}")               # dev-api, dev-web, prod-api, prod-web
