# Lesson 04 - Part 1: Creating lists
# Run: python lesson-04-lists-tuples\01_creating_lists.py

# A list stores MANY values in ONE variable, in order.
# Use square brackets [ ] and separate items with commas.
regions = ["ap-south-1", "us-east-1", "eu-west-1"]
ports = [22, 80, 443]
print(regions)
print(ports)

# A list can hold different types (but usually you keep one type per list)
mixed = ["web-1", 2, 4.5, True]
print(mixed)

# An empty list - you will add items later
servers = []
print(servers)

# len() tells you how many items are in the list
print(len(regions))      # 3
print(len(servers))      # 0

# split() from Lesson 03 gives you a list
tags = "prod,web,api".split(",")
print(tags)              # ['prod', 'web', 'api']
print(type(tags))        # <class 'list'>
