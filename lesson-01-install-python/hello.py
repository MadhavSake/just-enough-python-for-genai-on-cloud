# Lesson 01 - Your first Python program
# Run it (Windows):  python lesson-01-install-python\hello.py

# Lines that start with # are "comments".
# Python ignores them - they are notes for humans.

# print() shows text on the screen.
# Text must be inside quotes: "like this" or 'like this'.
print("Hello, World!")

# A variable is a name that stores a value, like a labelled box.
# The = sign means "put the value on the right into the box on the left".
name = "Alex"
age = 25

# print() can show several things separated by commas.
print("Hello,", name)

# An f-string (f before the quotes) lets you put variables inside text using { }.
print(f"{name} is {age} years old")

# type() tells you what kind of value a variable holds.
print(type(name))   # <class 'str'>  -> text (string)
print(type(age))    # <class 'int'>  -> whole number (integer)
