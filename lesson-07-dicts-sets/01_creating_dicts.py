# Lesson 07 - Part 1: Creating dictionaries
# Run: python lesson-07-dicts-sets\01_creating_dicts.py

# A dictionary stores KEY: VALUE pairs - data with labels.
# Use curly brackets { }. Each key is followed by a colon and its value.
server = {
    "name": "web-1",
    "region": "ap-south-1",
    "cpu": 72.5,
    "running": True,
}
print(server)

# Get a value by its KEY (not by position!)
print(server["name"])        # web-1
print(server["cpu"])         # 72.5

# get() is safer: it gives None (or a default) instead of an error if the key is missing
print(server.get("owner"))              # None
print(server.get("owner", "unknown"))   # unknown

# len() counts the key: value pairs
print(len(server))           # 4

# Keys are case-sensitive and must be unique. Values can be anything.
empty = {}
print(empty, type(empty))    # {} <class 'dict'>
