# Lesson 06 - Exercise 2 solution: Even and odd statistics
# Run: python lesson-06-loops\solutions\ex2_even_odd_stats.py

numbers = [12, 7, 3, 18, 25, 40, 9]

even_total = 0
odd_count = 0
evens = []

for n in numbers:
    if n % 2 == 0:
        even_total += n
        evens.append(n)
    else:
        odd_count += 1

print(f"Even numbers : {evens}")
print(f"Sum of evens : {even_total}")
print(f"Odd count    : {odd_count}")
