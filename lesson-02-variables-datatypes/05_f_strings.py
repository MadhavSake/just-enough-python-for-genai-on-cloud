# Lesson 02 - Part 5: f-strings
# Run: python lesson-02-variables-datatypes\05_f_strings.py

product = "Notebook"
quantity = 4
price = 49.5
total = quantity * price

# Put f before the quotes and variables inside { }
print(f"You bought {quantity} x {product}")

# You can do math inside the braces
print(f"Math inside braces: {quantity * price}")

# Formatting: add : and a format code after the value
print(f"2 decimal places: {total:.2f}")         # 198.00
print(f"With commas:      {1234567.891:,.2f}")  # 1,234,567.89
print(f"As a percentage:  {0.856:.1%}")         # 85.6%
