# Lesson 04 - Part 4: Useful list tools
# Run: python lesson-04-lists-tuples\04_list_tools.py

costs = [120.5, 80.0, 310.25, 45.0, 80.0]

# Math on number lists
print(len(costs))                     # 5 items
print(sum(costs))                     # 635.75
print(min(costs))                     # 45.0
print(max(costs))                     # 310.25
print(f"Average: {sum(costs) / len(costs):.2f}")   # 127.15

# Searching
print(80.0 in costs)                  # True
print(costs.count(80.0))              # 2
print(costs.index(310.25))            # 2  (position of the first match)

# Sorting
print(sorted(costs))                  # NEW sorted list, original unchanged
print(sorted(costs, reverse=True))    # biggest first
print(costs)                          # still the original order

costs.sort()                          # sorts the list ITSELF (changes it)
print(costs)

costs.reverse()                       # reverses the list itself
print(costs)

# Top 3 biggest costs: sort biggest first, then slice
print(sorted(costs, reverse=True)[:3])   # [310.25, 120.5, 80.0]

# Lists of strings: sort alphabetically and join into one string
names = ["db-1", "api-1", "web-1"]
print(sorted(names))                  # ['api-1', 'db-1', 'web-1']
print(", ".join(sorted(names)))       # api-1, db-1, web-1
