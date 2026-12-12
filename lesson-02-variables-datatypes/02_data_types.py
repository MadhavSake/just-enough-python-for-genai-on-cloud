# Lesson 02 - Part 2: Data types
# Run: python lesson-02-variables-datatypes\02_data_types.py

# The 4 basic data types
product = "Notebook"     # str   -> text (always inside quotes)
quantity = 3             # int   -> whole number
price = 49.5             # float -> number with a decimal point
in_stock = True          # bool  -> True or False (capital T / F)

# type() tells you what kind of value a variable holds
print(product, type(product))
print(quantity, type(quantity))
print(price, type(price))
print(in_stock, type(in_stock))

# "3" and 3 are NOT the same
print(type("3"))   # <class 'str'>  -> text
print(type(3))     # <class 'int'>  -> number
