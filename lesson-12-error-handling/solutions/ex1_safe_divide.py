# Lesson 12 - Exercise 1 solution: Safe divide
# Run: python lesson-12-error-handling\solutions\ex1_safe_divide.py

def safe_divide(a, b):
    """Return a / b, or None if it can't be done."""
    try:
        return a / b
    except ZeroDivisionError:
        print(f"  cannot divide {a} by zero")
    except TypeError:
        print(f"  cannot divide {a!r} by {b!r}")
    return None

for a, b in [(10, 4), (5, 0), ("10", 2), (7.5, 2.5)]:
    print(f"safe_divide({a!r}, {b!r}) = {safe_divide(a, b)}")
