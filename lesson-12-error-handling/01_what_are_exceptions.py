# Lesson 12 - Part 1: What are exceptions?
# Run: python lesson-12-error-handling\01_what_are_exceptions.py

# When something goes wrong while the program runs, Python "raises an exception".
# If nobody handles it, the program STOPS and prints a traceback.
# This file catches each one (you'll learn how in Part 2) so we can see them all.

risky_operations = [
    ("int('abc')",              lambda: int("abc")),
    ("10 / 0",                  lambda: 10 / 0),
    ("['a'][5]",                lambda: ["a"][5]),
    ("{'a': 1}['b']",           lambda: {"a": 1}["b"]),
    ("'5' + 1",                 lambda: "5" + 1),
    ("open('missing.txt')",     lambda: open("missing.txt")),
    ("undefined_name",          lambda: undefined_name),     # this name was never created
]

for code, operation in risky_operations:
    try:
        operation()
    except Exception as error:
        print(f"{code:<22} -> {type(error).__name__}: {error}")

# How to read a traceback (the red text when a program crashes):
#   Traceback (most recent call last):
#     File "app.py", line 12, in <module>      <- WHERE it happened (file + line)
#       total = price + tax                    <- the line of code
#   TypeError: can only concatenate str ...    <- WHAT happened (read this first!)
# Always start reading from the LAST line.
