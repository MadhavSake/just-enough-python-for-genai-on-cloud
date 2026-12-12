# Lesson 08 - Part 3: Default values and keyword arguments
# Run: python lesson-08-functions\03_default_keyword_args.py

# A default value is used when the caller doesn't pass that argument
def monthly_cost(cost_per_hour, count=1, hours=730):
    return cost_per_hour * count * hours

print(f"{monthly_cost(0.05):.2f}")             # count=1, hours=730 -> 36.50
print(f"{monthly_cost(0.05, 3):.2f}")          # count=3            -> 109.50
print(f"{monthly_cost(0.05, 3, 100):.2f}")     # all three given    -> 15.00

# Keyword arguments: name the parameter, then the order doesn't matter
print(f"{monthly_cost(0.05, hours=100):.2f}")  # skip count, set hours -> 5.00
print(f"{monthly_cost(hours=100, cost_per_hour=0.05, count=2):.2f}")   # -> 10.00

# Keyword arguments make calls easier to read:
#   create_server("web-1", "t3.micro", True)          <- what is True?
#   create_server(name="web-1", size="t3.micro", public=True)   <- clear!
def create_server(name, size="small", public=False):
    visibility = "public" if public else "private"
    return f"{name} ({size}, {visibility})"

print(create_server("web-1"))
print(create_server("web-2", public=True))
print(create_server(name="db-1", size="large"))

# Rule: parameters WITH defaults must come AFTER parameters without defaults
#   def f(a, b=1):   OK
#   def f(a=1, b):   SyntaxError
