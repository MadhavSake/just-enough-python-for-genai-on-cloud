# Lesson 05 - Part 3: elif (else if) for more than two choices
# Run: python lesson-05-if-else\03_elif.py

cpu = 78

# Python checks from top to bottom and runs ONLY the first block that is True
if cpu > 90:
    status = "CRITICAL"
elif cpu > 75:
    status = "WARNING"
elif cpu > 50:
    status = "NORMAL"
else:
    status = "LOW"

print(f"CPU {cpu}% -> {status}")    # CPU 78% -> WARNING

# Order matters! Check the biggest value first.
# If "cpu > 50" were first, 78 would match it and print NORMAL - wrong.

# Another example: pick the server size for each environment
env = "staging"
if env == "prod":
    instance_size = "large"
elif env == "staging":
    instance_size = "medium"
else:
    instance_size = "small"
print(f"{env} uses {instance_size} servers")
