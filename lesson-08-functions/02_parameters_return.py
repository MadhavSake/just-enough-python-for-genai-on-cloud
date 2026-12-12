# Lesson 08 - Part 2: Parameters and return values
# Run: python lesson-08-functions\02_parameters_return.py

# Parameters are inputs. The values you pass in are called arguments.
def greet(name):
    print(f"Hello, {name}!")

greet("Asha")                      # "Asha" is the argument
greet("Ravi")

# return sends a value BACK to the caller, so you can use it later
def monthly_cost(cost_per_hour, hours):
    return cost_per_hour * hours

web_cost = monthly_cost(0.05, 730)
db_cost = monthly_cost(0.20, 730)
print(f"Web: ${web_cost:.2f} | DB: ${db_cost:.2f} | Total: ${web_cost + db_cost:.2f}")

# print vs return:
#   print  -> shows text on the screen, gives nothing back
#   return -> gives a value back, shows nothing
def add_print(a, b):
    print(a + b)

def add_return(a, b):
    return a + b

x = add_print(2, 3)                # prints 5, but x is None
y = add_return(2, 3)               # prints nothing, y is 5
print("x =", x, "| y =", y)

# return ends the function immediately
def status(cpu):
    if cpu > 90:
        return "CRITICAL"
    if cpu > 75:
        return "WARNING"
    return "OK"

print(status(95), status(80), status(10))

# Return several values (Python packs them into a tuple)
def min_max(values):
    return min(values), max(values)

low, high = min_max([45, 93, 78])  # unpack the tuple
print(f"Low: {low}, High: {high}")
