# Lesson 03 - Exercise 1 solution: Name formatter
# Run: python lesson-03-strings\solutions\ex1_name_formatter.py

full_name = "   alex   johnson  "

clean_name = " ".join(full_name.split()).title()   # split() also removes extra spaces in the middle
first_name = clean_name.split()[0]
last_name = clean_name.split()[1]
initials = first_name[0] + last_name[0]

print(f"Name: {clean_name} | Initials: {initials} | Length: {len(clean_name)}")
