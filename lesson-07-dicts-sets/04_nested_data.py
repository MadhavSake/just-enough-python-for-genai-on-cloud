# Lesson 07 - Part 4: Nested data - lists of dicts and dicts inside dicts
# Run: python lesson-07-dicts-sets\04_nested_data.py

# --- A list of dictionaries: a table of records ---
servers = [
    {"name": "web-1", "cpu": 45, "env": "prod"},
    {"name": "web-2", "cpu": 93, "env": "prod"},
    {"name": "dev-1", "cpu": 20, "env": "dev"},
]
print(servers[1]["name"])            # web-2  (item 1, then key "name")

for s in servers:
    if s["cpu"] > 90:
        print(f"{s['name']} is busy ({s['cpu']}%)")

# --- A dict with lists inside ---
team = {"name": "platform", "members": ["Asha", "Ravi", "Meera"]}
print(team["members"][0])            # Asha

# --- Dicts inside a dict: settings with groups ---
config = {
    "app": {"name": "payments", "port": 8080},
    "database": {"host": "db.internal", "port": 5432},
}
print(config["database"]["host"])    # db.internal
print(config["app"]["port"])         # 8080

# --- The format AI chat APIs use: a list of message dicts ---
messages = [
    {"role": "system", "content": "You are a helpful cloud assistant."},
    {"role": "user", "content": "Why is my server slow?"},
]
messages.append({"role": "assistant", "content": "Check CPU and memory first."})
for m in messages:
    print(f"{m['role']:>9}: {m['content']}")
