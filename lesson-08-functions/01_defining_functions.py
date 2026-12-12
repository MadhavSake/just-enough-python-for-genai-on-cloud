# Lesson 08 - Part 1: Defining and calling functions
# Run: python lesson-08-functions\01_defining_functions.py

# A function is a named block of code you can run again and again.
# def = "define". The code inside is indented.
def show_banner():
    """Print a banner. (This line in triple quotes is a docstring - it describes the function.)"""
    print("=" * 30)
    print("   Cloud Health Report")
    print("=" * 30)

# Defining a function does NOT run it. You must CALL it, with brackets:
show_banner()
print("...report content...")
show_banner()                     # reuse it as many times as you like

# Why use functions?
# 1. Write once, use many times (no copy-paste)
# 2. Fix a bug in ONE place
# 3. Give a name to a piece of logic, so code is easier to read

# help() shows the docstring
help(show_banner)
