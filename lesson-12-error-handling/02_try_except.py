# Lesson 12 - Part 2: try / except
# Run: python lesson-12-error-handling\02_try_except.py

# Put risky code in "try". If an exception happens, Python jumps to "except"
# instead of crashing.
text = "abc"
try:
    number = int(text)
    print("Converted:", number)
except ValueError:
    print(f"'{text}' is not a whole number")

print("The program keeps running!")

# "as error" gives you the exception object, so you can show its message
try:
    result = 10 / 0
except ZeroDivisionError as error:
    print("Problem:", error)              # division by zero

# Different exceptions, different handling
def get_port(config: dict) -> int:
    try:
        return int(config["port"])
    except KeyError:
        print("  'port' is missing, using 8080")
        return 8080
    except ValueError:
        print(f"  port '{config['port']}' is not a number, using 8080")
        return 8080

print(get_port({"port": "443"}))
print(get_port({}))
print(get_port({"port": "http"}))

# Several exception types handled the same way: put them in a tuple
for value in ["12.5", "-3", "1e3", "abc", ""]:
    try:
        print(f"{value!r:>7} -> {float(value)}")
    except (ValueError, TypeError):
        print(f"{value!r:>7} -> not a number")
# try/except accepts "-3" and "1e3", which isdigit() (Lesson 05) would reject
