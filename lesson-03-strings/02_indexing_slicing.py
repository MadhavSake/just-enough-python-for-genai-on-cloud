# Lesson 03 - Part 2: Indexing and slicing
# Run: python lesson-03-strings\02_indexing_slicing.py

word = "PYTHON"
#       P  Y  T  H  O  N
# index 0  1  2  3  4  5
# neg  -6 -5 -4 -3 -2 -1

# Indexing: get ONE character. Counting starts at 0!
print(word[0])      # P  (first)
print(word[3])      # H
print(word[-1])     # N  (last)
print(word[-2])     # O  (second from the end)

# Slicing: get a PART of the text -> text[start:end]
# start is included, end is NOT included
print(word[0:2])    # PY
print(word[2:5])    # THO
print(word[:3])     # PYT  (from the beginning)
print(word[3:])     # HON  (to the end)
print(word[-3:])    # HON  (last 3 characters)

# Step: text[start:end:step]
print(word[::2])    # PTO  (every 2nd character)
print(word[::-1])   # NOHTYP (reversed)

# Real example: get the year, month and day from a date
date = "2026-12-12"
print(date[:4], date[5:7], date[8:])   # 2026 12 12
