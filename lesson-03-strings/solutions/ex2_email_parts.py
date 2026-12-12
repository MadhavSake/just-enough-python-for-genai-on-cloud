# Lesson 03 - Exercise 2 solution: Email parts
# Run: python lesson-03-strings\solutions\ex2_email_parts.py

email = "Alex.Johnson@Example.com"

email = email.lower()
username = email.split("@")[0]
domain = email.split("@")[1]

print(f"Username: {username}")
print(f"Domain: {domain}")
print(f"Is .com: {email.endswith('.com')}")
