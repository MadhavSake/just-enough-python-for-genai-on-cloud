# Lesson 06 - Exercise 1 solution: Multiplication table
# Run: python lesson-06-loops\solutions\ex1_multiplication_table.py

number = 7

for i in range(1, 11):
    print(f"{number} x {i:>2} = {number * i:>2}")
