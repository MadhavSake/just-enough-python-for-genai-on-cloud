# Lesson 02 - Part 3: Math
# Run: python lesson-02-variables-datatypes\03_math.py

quantity = 4
price = 49.5
total = quantity * price
print("Total:", total)              # 198.0

print("Add       7 + 2  =", 7 + 2)    # 9
print("Subtract  7 - 2  =", 7 - 2)    # 5
print("Multiply  7 * 2  =", 7 * 2)    # 14
print("Divide    7 / 2  =", 7 / 2)    # 3.5  (always gives a float)
print("Floor     7 // 2 =", 7 // 2)   # 3    (drops the decimal part)
print("Remainder 7 % 2  =", 7 % 2)    # 1    (what is left over)
print("Power     2 ** 3 =", 2 ** 3)   # 8    (2 x 2 x 2)

# Common use of %: check if a number is even
number = 10
print(number, "% 2 =", number % 2)  # 0 -> even
