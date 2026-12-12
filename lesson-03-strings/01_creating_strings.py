# Lesson 03 - Part 1: Creating strings
# Run: python lesson-03-strings\01_creating_strings.py

# A string is text inside quotes. Single and double quotes work the same.
city = "Paris"
country = 'France'
print(city, country)

# Use one type of quote outside when the text has the other type inside.
message = "It's working"
print(message)

# Triple quotes create a string that spans many lines.
note = """Line one
Line two
Line three"""
print(note)

# Escape characters start with a backslash \
print("Name:\tAlex")         # \t = tab (a big space)
print("First line\nSecond")  # \n = new line
print("He said \"Hi\"")      # \" = a double quote inside double quotes
print("C:\\Users\\Alex")     # \\ = one backslash

# Raw strings: put r before the quotes and backslashes are kept as they are.
# Very useful for Windows paths.
print(r"C:\new\test")        # C:\new\test

# len() counts the characters (spaces count too!)
print(len("Hello World"))    # 11
