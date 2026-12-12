# Lesson 06 - Part 1: The for loop
# Run: python lesson-06-loops\01_for_loop.py

# A for loop repeats the indented lines once for EACH item in a list.
servers = ["web-1", "web-2", "db-1"]

for server in servers:
    print(f"Checking {server}...")

print("All servers checked.")      # not indented -> runs once, after the loop

# How it works:
#   1st round: server = "web-1"
#   2nd round: server = "web-2"
#   3rd round: server = "db-1"
#   no more items -> the loop ends

# It works on tuples and strings too
for env in ("dev", "staging", "prod"):
    print("Deploying to", env)

for letter in "AWS":
    print(letter)

# Tip: name the loop variable as the singular of the list:
#   for server in servers / for cost in costs / for message in messages
