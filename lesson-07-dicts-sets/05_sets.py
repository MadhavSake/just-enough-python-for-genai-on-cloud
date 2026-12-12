# Lesson 07 - Part 5: Sets - unique values only
# Run: python lesson-07-dicts-sets\05_sets.py

# A set stores UNIQUE values, with NO order. Use curly brackets with values only.
regions = {"ap-south-1", "us-east-1", "ap-south-1"}
print(regions)                 # the duplicate is gone (order may differ)
print(len(regions))            # 2

# The fastest way to remove duplicates from a list
tags = ["prod", "web", "prod", "api", "web"]
unique_tags = set(tags)
print(sorted(unique_tags))     # ['api', 'prod', 'web']

# Add and remove
unique_tags.add("db")
unique_tags.discard("web")     # no error if it's missing
print(sorted(unique_tags))     # ['api', 'db', 'prod']

# Checking with "in" is very fast on a set
ALLOWED_REGIONS = {"ap-south-1", "us-east-1", "eu-west-1"}
print("ap-south-1" in ALLOWED_REGIONS)    # True

# --- Set maths ---
server_a = {"python", "nginx", "redis"}
server_b = {"python", "postgres", "redis"}
print(sorted(server_a | server_b))   # union: in either   -> all 4
print(sorted(server_a & server_b))   # intersection: in both -> ['python', 'redis']
print(sorted(server_a - server_b))   # difference: only in a -> ['nginx']

# An empty set must be made with set(), because {} is an empty DICT
empty_set = set()
print(type(empty_set), type({}))     # <class 'set'> <class 'dict'>
