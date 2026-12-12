# Lesson 06 - Part 4: break and continue
# Run: python lesson-06-loops\04_break_continue.py

# --- break: stop the loop completely ---
servers = ["web-1", "web-2", "db-1", "cache-1"]
for server in servers:
    print("Looking at", server)
    if server == "db-1":
        print("Found the database server!")
        break                         # no need to check the rest
print()

# --- continue: skip the rest of THIS round and go to the next item ---
values = ["10", "abc", "25", "", "40"]
total = 0
for value in values:
    if not value.isdigit():
        print(f"Skipping bad value: '{value}'")
        continue                      # jump to the next value
    total += int(value)
print("Total of valid values:", total)  # 75
print()

# --- for ... else: the else runs only if the loop did NOT break ---
for server in servers:
    if server == "queue-1":
        print("Found queue-1")
        break
else:
    print("queue-1 was not found in the list")
