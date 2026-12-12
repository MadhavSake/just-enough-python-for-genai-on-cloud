# Lesson 05 - Part 2: if and else
# Run: python lesson-05-if-else\02_if_else.py

cpu = 92

# if: run the indented lines ONLY when the condition is True
if cpu > 90:
    print("CPU is very high!")
    print("Consider adding a server.")

print("This line always runs (it is not indented).")

# if / else: one of the two blocks ALWAYS runs
disk_used_percent = 40
if disk_used_percent > 80:
    print("Disk almost full")
else:
    print("Disk is fine")

# The rules:
# 1. The if line ends with a colon  :
# 2. The lines inside are indented (4 spaces is the standard)
# 3. else has no condition, and also ends with :
