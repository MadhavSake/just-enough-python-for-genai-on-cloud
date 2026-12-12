# Lesson 02 - Part 6: Rules for naming variables
# Run: python lesson-02-variables-datatypes\06_naming_rules.py

# Good names: lowercase words joined by underscores (snake_case)
first_name = "Alex"
price_per_item = 49.5
quantity = 4
total = price_per_item * quantity

# Bad names (remove the # to see the error):
# 2price = 5          -> a name cannot start with a number
# total price = 5     -> a name cannot contain a space

# Names are case-sensitive: price and Price are different variables
price = 10
Price = 20
print(price, Price)   # 10 20

# Constants: values that should never change, written in CAPITALS
TAX_RATE = 0.18
print(f"{first_name}'s tax: {total * TAX_RATE:.2f}")   # Alex's tax: 35.64
