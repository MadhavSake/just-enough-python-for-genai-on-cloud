# Lesson 05 - Part 6: Nested if and the one-line if
# Run: python lesson-05-if-else\06_nested_and_short_if.py

# --- Nested if: an if inside another if (indent one more level) ---
env = "prod"
cpu = 95

if env == "prod":
    print("Checking production...")
    if cpu > 90:
        print("  Production CPU is critical -> page the on-call engineer")
    else:
        print("  Production CPU is fine")
else:
    print("Not production, no alert needed")

# Tip: too many levels are hard to read. Often 'and' is cleaner:
if env == "prod" and cpu > 90:
    print("Same check, written with 'and'")

# --- One-line if (conditional expression): value_if_true if condition else value_if_false ---
disk = 85
status = "FULL" if disk > 80 else "OK"
print(f"Disk status: {status}")

items = 1
print(f"{items} {'item' if items == 1 else 'items'} in the cart")
