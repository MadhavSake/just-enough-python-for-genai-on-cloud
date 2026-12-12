# Lesson 13 - Part 3: Using a package (a folder of modules)
# Run: python lesson-13-modules-pip-venv\03_using_a_package.py

# mytools/ is a folder with __init__.py, costs.py and text.py inside.

# Import from a module inside the package
from mytools.costs import HOURS_PER_MONTH
print("Hours per month:", HOURS_PER_MONTH)

# Import names that __init__.py made available at the top level
from mytools import monthly_cost, yearly_cost, clean_name, mask_secret
print(f"Monthly: ${monthly_cost(0.096, 2):.2f} | Yearly: ${yearly_cost(0.096, 2):,.2f}")
print(clean_name("  Payments   API "))
print(mask_secret("sk-live-1234567890abcd"))

# Import the whole package with a short name
import mytools as mt
print(mt.clean_name("Order Service"))
