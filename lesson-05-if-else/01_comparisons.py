# Lesson 05 - Part 1: Comparison operators
# Run: python lesson-05-if-else\01_comparisons.py

# A comparison asks a question. The answer is always True or False (a bool).
cpu = 85
print(cpu > 80)        # True   greater than
print(cpu < 80)        # False  less than
print(cpu >= 85)       # True   greater than or equal
print(cpu <= 50)       # False  less than or equal
print(cpu == 85)       # True   equal to      (two = signs!)
print(cpu != 85)       # False  not equal to

# Strings can be compared too (case-sensitive!)
env = "prod"
print(env == "prod")   # True
print(env == "PROD")   # False
print(env != "dev")    # True

# You can store the answer in a variable
is_high = cpu > 80
print(is_high, type(is_high))   # True <class 'bool'>

# Chain comparisons: is cpu between 50 and 90?
print(50 <= cpu <= 90)          # True
