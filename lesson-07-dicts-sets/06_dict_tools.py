# Lesson 07 - Part 6: Useful tools for dicts
# Run: python lesson-07-dicts-sets\06_dict_tools.py

# --- Build a dict from two lists with zip ---
names = ["web-1", "web-2", "db-1"]
cpus = [45, 93, 78]
cpu_by_server = dict(zip(names, cpus))
print(cpu_by_server)                 # {'web-1': 45, 'web-2': 93, 'db-1': 78}

# --- Dict comprehension: build a dict in one line ---
busy = {name: cpu for name, cpu in cpu_by_server.items() if cpu > 50}
print(busy)                          # {'web-2': 93, 'db-1': 78}

name_lengths = {n: len(n) for n in names}
print(name_lengths)

# --- Find the key with the biggest value ---
busiest = max(cpu_by_server, key=cpu_by_server.get)
print("Busiest server:", busiest)    # web-2

# --- Sort keys by their values (biggest first) ---
ranked = sorted(cpu_by_server, key=cpu_by_server.get, reverse=True)
print(ranked)                        # ['web-2', 'db-1', 'web-1']
for name in ranked:
    print(f"{name}: {cpu_by_server[name]}%")

# --- Copy: = does NOT copy a dict (same trap as lists) ---
original = {"replicas": 1}
copy_of = original.copy()
copy_of["replicas"] = 5
print(original, copy_of)             # {'replicas': 1} {'replicas': 5}
