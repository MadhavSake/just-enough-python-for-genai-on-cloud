# Lesson 06 - Part 5: The while loop
# Run: python lesson-06-loops\05_while_loop.py

# while repeats AS LONG AS the condition is True.
# Use it when you don't know in advance how many rounds you need.
count = 3
while count > 0:
    print("Countdown:", count)
    count -= 1                  # IMPORTANT: change the variable, or the loop never ends!
print("Done")

# --- Retry pattern: try up to MAX_RETRIES times ---
MAX_RETRIES = 3
attempt = 1
results = ["timeout", "timeout", "success"]   # pretend results of a connection

while attempt <= MAX_RETRIES:
    result = results[attempt - 1]
    print(f"Attempt {attempt}: {result}")
    if result == "success":
        print("Connected!")
        break
    attempt += 1
else:
    print("All retries failed")

# WARNING: a loop whose condition never becomes False runs forever.
# If that happens, press Ctrl + C in the terminal to stop it.
