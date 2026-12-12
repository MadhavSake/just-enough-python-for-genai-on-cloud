# Lesson 06 - Part 2: range() - repeat a number of times
# Run: python lesson-06-loops\02_range.py

# range(5) gives the numbers 0, 1, 2, 3, 4  (5 numbers, the end is NOT included)
for i in range(5):
    print("Round", i)

# range(start, stop)
for i in range(1, 4):
    print("Attempt", i)          # 1, 2, 3

# range(start, stop, step)
for i in range(0, 20, 5):
    print("Position", i)         # 0, 5, 10, 15

# Counting down
for i in range(3, 0, -1):
    print(i)                     # 3, 2, 1
print("Deploy!")

# See all the numbers at once by turning range into a list
print(list(range(1, 11)))        # [1, 2, ..., 10]
