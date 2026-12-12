# Lesson 03 - Part 4: Searching inside text
# Run: python lesson-03-strings\04_searching_text.py

log = "ERROR: database connection timeout"

# in -> True or False: is this text inside the other text?
print("timeout" in log)          # True
print("warning" in log)          # False
print("error" in log)            # False  (case-sensitive!)
print("error" in log.lower())    # True   (lower first, then search)

# startswith / endswith
file_name = "report.pdf"
print(file_name.endswith(".pdf"))     # True
print(log.startswith("ERROR"))        # True

# find -> position of the first match, or -1 if not found
print(log.find("database"))      # 7
print(log.find("disk"))          # -1

# count -> how many times it appears
print("banana".count("a"))       # 3

# Checking what a string contains
print("12345".isdigit())         # True  (only digits)
print("12.5".isdigit())          # False (the dot is not a digit)
print("Alex".isalpha())          # True  (only letters)
print("   ".isspace())           # True  (only spaces)
