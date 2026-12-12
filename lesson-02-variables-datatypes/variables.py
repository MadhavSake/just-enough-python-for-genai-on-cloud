# Lesson 02 - Variables, Data Types & f-strings
# Run it (Windows):  python lesson-02-variables-datatypes\variables.py

# ---------------------------------------------------------------
# 1. Variables and the 4 basic data types
# ---------------------------------------------------------------
# Every value in Python has a "type". The 4 you will use most:
product = "Notebook"     # str   -> text (always inside quotes)
quantity = 3             # int   -> whole number
price = 49.5             # float -> number with a decimal point
in_stock = True          # bool  -> True or False (capital T / F)

print("--- 1. Data types ---")
print(product, type(product))
print(quantity, type(quantity))
print(price, type(price))
print(in_stock, type(in_stock))

# A variable can be changed later - the new value replaces the old one.
quantity = 4
print("New quantity:", quantity)

# ---------------------------------------------------------------
# 2. Doing math
# ---------------------------------------------------------------
print("\n--- 2. Math ---")          # \n prints an empty line first
total = quantity * price
print("Total:", total)              # 198.0

print("Add       7 + 2  =", 7 + 2)    # 9
print("Subtract  7 - 2  =", 7 - 2)    # 5
print("Multiply  7 * 2  =", 7 * 2)    # 14
print("Divide    7 / 2  =", 7 / 2)    # 3.5  (always gives a float)
print("Floor     7 // 2 =", 7 // 2)   # 3    (drops the decimal part)
print("Remainder 7 % 2  =", 7 % 2)    # 1    (what is left over)
print("Power     2 ** 3 =", 2 ** 3)   # 8    (2 x 2 x 2)

# ---------------------------------------------------------------
# 3. Changing one type into another (type conversion)
# ---------------------------------------------------------------
print("\n--- 3. Type conversion ---")
# Numbers typed by a user or read from a file arrive as text (str).
age_text = "20"
age_number = int(age_text)          # str -> int
print(age_number + 1)               # 21
# print(age_text + 1)               # Error! You can't add text and a number.

print(float("3.75"))                # str -> float  : 3.75
print(str(100))                     # int -> str    : "100"
print(int(9.99))                    # float -> int  : 9 (cuts the decimal)

# ---------------------------------------------------------------
# 4. f-strings: putting values inside text
# ---------------------------------------------------------------
print("\n--- 4. f-strings ---")
print(f"You bought {quantity} x {product}")
print(f"Math inside braces: {quantity * price}")
print(f"2 decimal places: {total:.2f}")        # 198.00
print(f"With commas:      {1234567.891:,.2f}")  # 1,234,567.89
print(f"As a percentage:  {0.856:.1%}")         # 85.6%

# ---------------------------------------------------------------
# 5. Rules for naming variables
# ---------------------------------------------------------------
# - Use lowercase words joined by underscores: first_name, total_price
# - A name cannot start with a number:  2price = 5  -> error
# - Names are case-sensitive: price and Price are two different variables
# - Values that should never change are written in CAPITALS (constants)
TAX_RATE = 0.18
print("\n--- 5. Constant ---")
print(f"Tax: {total * TAX_RATE:.2f}")
