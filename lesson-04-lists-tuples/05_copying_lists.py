# Lesson 04 - Part 5: Copying lists (an important trap!)
# Run: python lesson-04-lists-tuples\05_copying_lists.py

# = does NOT copy a list. Both names point to the SAME list.
original = ["web-1", "web-2"]
same_list = original
same_list.append("web-3")
print(original)          # ['web-1', 'web-2', 'web-3']  <- original changed too!

# To make a real copy, use .copy() (or [:] or list())
original = ["web-1", "web-2"]
real_copy = original.copy()
real_copy.append("web-3")
print(original)          # ['web-1', 'web-2']  <- unchanged
print(real_copy)         # ['web-1', 'web-2', 'web-3']

# Other ways to copy
copy2 = original[:]
copy3 = list(original)
print(copy2, copy3)

# Joining lists with + makes a NEW list
web = ["web-1", "web-2"]
db = ["db-1"]
all_servers = web + db
print(all_servers)       # ['web-1', 'web-2', 'db-1']

# * repeats a list
print([0] * 5)           # [0, 0, 0, 0, 0]
