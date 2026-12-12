# Lesson 07 - Part 2: Adding, changing and removing
# Run: python lesson-07-dicts-sets\02_changing_dicts.py

server = {"name": "web-1", "cpu": 72.5}

# Add a new key (or change an existing one) with the same syntax
server["region"] = "ap-south-1"      # new key -> added
server["cpu"] = 88.0                 # existing key -> changed
print(server)

# update() adds/changes many keys at once
server.update({"cpu": 91.0, "env": "prod"})
print(server)

# Check if a KEY exists with: in
print("env" in server)               # True
print("owner" in server)             # False

# Remove a key
removed = server.pop("env")          # removes and gives back the value
print("Removed:", removed)           # prod
del server["region"]                 # removes, gives nothing back
print(server)                        # {'name': 'web-1', 'cpu': 91.0}

# Merge two dicts into a NEW dict (the right side wins on duplicate keys)
defaults = {"replicas": 1, "log_level": "INFO"}
overrides = {"replicas": 3}
config = defaults | overrides
print(config)                        # {'replicas': 3, 'log_level': 'INFO'}
