# Lesson 12 - Exercise 2 solution: Parse numbers with try/except
# Run: python lesson-12-error-handling\solutions\ex2_parse_numbers.py

values = ["12.5", "-3", "1e3", "abc", "", "0.75", " 42 "]

numbers, rejected = [], []
for value in values:
    try:
        numbers.append(float(value))
    except ValueError:
        rejected.append(value)

isdigit_would_accept = [v for v in values if v.isdigit()]

print(f"Numbers  : {numbers}")
print(f"Rejected : {rejected}")
print(f"Total    : {sum(numbers)}")
print(f"isdigit() would only accept: {isdigit_would_accept}")
