# Lesson 05 - Part 4: and, or, not
# Run: python lesson-05-if-else\04_and_or_not.py

cpu = 85
memory = 70
env = "prod"

# and -> True only if BOTH sides are True
if cpu > 80 and memory > 80:
    print("Both CPU and memory are high")
else:
    print("Not both are high")

# or -> True if AT LEAST ONE side is True
if cpu > 80 or memory > 80:
    print("At least one resource is high")

# not -> flips True to False and False to True
maintenance_mode = False
if not maintenance_mode:
    print("Service is open for users")

# Combine them. Use brackets to make the meaning clear.
if env == "prod" and (cpu > 80 or memory > 80):
    print("Alert the on-call team!")

# Quick table:
# True  and False -> False      True  or False -> True      not True  -> False
# True  and True  -> True       False or False -> False     not False -> True
