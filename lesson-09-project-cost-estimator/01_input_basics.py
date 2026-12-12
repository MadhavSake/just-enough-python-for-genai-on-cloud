# Lesson 09 - Part 1: Getting input from the user
# Run: python lesson-09-project-cost-estimator\01_input_basics.py

# input() shows a message, waits for the user to type and press Enter,
# and gives back what they typed - ALWAYS as text (str).
name = input("What is your name? ")
print(f"Hello, {name}!")

# Numbers arrive as text too, so convert them
count_text = input("How many servers? ")
print("You typed:", repr(count_text), type(count_text))   # repr shows the quotes

# Safe conversion: keep asking until the input is valid
while True:
    count_text = input("How many servers (whole number)? ").strip()
    if count_text.isdigit() and int(count_text) > 0:
        count = int(count_text)
        break
    print("Please type a whole number greater than 0.")

print(f"OK, {count} servers.")

# Choices: clean the text before comparing
answer = input("Production? (y/n) ").strip().lower()
is_prod = answer in ("y", "yes")
print("Production:", is_prod)
