# Lesson 04 - Part 2: Indexing, slicing and changing items
# Run: python lesson-04-lists-tuples\02_indexing_slicing.py

servers = ["web-1", "web-2", "db-1", "cache-1", "queue-1"]
#  index:     0        1        2        3          4
#  negative: -5       -4       -3       -2         -1

# Indexing and slicing work exactly like strings
print(servers[0])        # web-1
print(servers[-1])       # queue-1
print(servers[1:3])      # ['web-2', 'db-1']
print(servers[:2])       # ['web-1', 'web-2']
print(servers[-2:])      # ['cache-1', 'queue-1']

# BIG difference from strings: lists are MUTABLE (you CAN change them)
servers[0] = "web-1-new"
print(servers)           # ['web-1-new', 'web-2', 'db-1', 'cache-1', 'queue-1']

# A list inside a list (nested list)
matrix = [[1, 2, 3], [4, 5, 6]]
print(matrix[1])         # [4, 5, 6]
print(matrix[1][2])      # 6  -> row 1, item 2
