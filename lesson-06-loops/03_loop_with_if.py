# Lesson 06 - Part 3: Loops + if = real work
# Run: python lesson-06-loops\03_loop_with_if.py

cpu_values = [45, 92, 78, 95, 30]

# --- Filter: show only the high values ---
for cpu in cpu_values:
    if cpu > 90:
        print(f"High CPU: {cpu}%")

# --- Count: how many values are high? ---
high_count = 0                       # start the counter at 0, BEFORE the loop
for cpu in cpu_values:
    if cpu > 90:
        high_count = high_count + 1  # same as: high_count += 1
print("High CPU count:", high_count) # 2

# --- Total: add up values ---
costs = [120.5, 80.0, 45.25]
total = 0
for cost in costs:
    total += cost
print("Total cost:", total)          # 245.75

# --- Build a new list ---
healthy = []                         # start with an empty list
for cpu in cpu_values:
    if cpu <= 90:
        healthy.append(cpu)
print("Healthy values:", healthy)    # [45, 78, 30]

# --- Convert a whole list of text to numbers (promised in Lesson 04!) ---
ports_text = "22,80,443".split(",")  # ['22', '80', '443'] - text!
ports = []
for p in ports_text:
    ports.append(int(p))
print(ports, "sum:", sum(ports))     # [22, 80, 443] sum: 545
