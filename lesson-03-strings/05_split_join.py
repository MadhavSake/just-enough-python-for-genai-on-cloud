# Lesson 03 - Part 5: split and join
# Run: python lesson-03-strings\05_split_join.py

# split() breaks text into pieces and gives you a LIST of strings.
# (You'll learn lists properly in Lesson 04. For now: use [0], [1]... to get a piece.)
sentence = "Python is easy to learn"
words = sentence.split()          # split on spaces
print(words)                      # ['Python', 'is', 'easy', 'to', 'learn']
print(words[0])                   # Python
print(len(words))                 # 5 words

# Split on any separator
csv_line = "alex,25,paris"
parts = csv_line.split(",")
print(parts)                      # ['alex', '25', 'paris']
print(parts[2])                   # paris

# maxsplit: split only the first N times
log = "2026-12-12 ERROR Disk is almost full"
print(log.split(" ", 2))          # ['2026-12-12', 'ERROR', 'Disk is almost full']

# join() is the opposite: glues pieces together with a separator
pieces = ["prod", "payments", "bucket"]
print("-".join(pieces))           # prod-payments-bucket
print(" ".join(pieces))           # prod payments bucket

# Combine them: replace commas with " | "
print(" | ".join(csv_line.split(",")))   # alex | 25 | paris
