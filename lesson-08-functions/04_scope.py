# Lesson 08 - Part 4: Scope - where a variable exists
# Run: python lesson-08-functions\04_scope.py

# A variable created INSIDE a function is LOCAL: it only exists inside it.
def calculate():
    result = 42                    # local variable
    return result

print(calculate())
# print(result)                    # NameError: result only lives inside calculate()

# A variable created OUTSIDE (at the top level) is GLOBAL: functions can READ it.
TAX_RATE = 0.18                    # global constant

def add_tax(amount):
    return amount * (1 + TAX_RATE) # reading a global is fine

print(f"{add_tax(100):.2f}")       # 118.00

# Same name inside and outside = two different variables
region = "us-east-1"
def show_region():
    region = "ap-south-1"          # a NEW local variable, the global is untouched
    print("Inside:", region)

show_region()
print("Outside:", region)          # still us-east-1

# Best practice: pass values IN as parameters and get results OUT with return.
# Avoid changing global variables from inside functions.
def increase(counter):
    return counter + 1

count = 0
count = increase(count)
count = increase(count)
print("Count:", count)             # 2
