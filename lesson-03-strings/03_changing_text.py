# Lesson 03 - Part 3: Changing text with string methods
# Run: python lesson-03-strings\03_changing_text.py

# A "method" is a function that belongs to a value. You call it with a dot: text.upper()

name = "alex johnson"
print(name.upper())        # ALEX JOHNSON
print(name.lower())        # alex johnson
print(name.title())        # Alex Johnson
print(name.capitalize())   # Alex johnson

# strip() removes spaces (and new lines) from both ends
raw_input = "   hello   "
print(f"[{raw_input.strip()}]")    # [hello]
print(f"[{raw_input.lstrip()}]")   # [hello   ]  left side only
print(f"[{raw_input.rstrip()}]")   # [   hello]  right side only

# replace(old, new) swaps every match
app = "payments api service"
print(app.replace(" ", "-"))       # payments-api-service

# Strings are IMMUTABLE: methods return a NEW string, the original stays the same.
env = "PROD"
env.lower()
print(env)              # PROD  (unchanged!)
env = env.lower()       # store the result to keep it
print(env)              # prod

# Methods can be chained (they run left to right)
print("  My App  ".strip().lower().replace(" ", "-"))   # my-app
