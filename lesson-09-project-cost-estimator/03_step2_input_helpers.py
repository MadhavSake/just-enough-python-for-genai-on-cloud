# Lesson 09 - Part 3 (Step 2): Reusable input helpers
# Run: python lesson-09-project-cost-estimator\03_step2_input_helpers.py

def ask_int(prompt: str, minimum: int = 1, maximum: int = 1000) -> int:
    """Keep asking until the user types a whole number between minimum and maximum."""
    while True:
        text = input(prompt).strip()
        if text.isdigit() and minimum <= int(text) <= maximum:
            return int(text)
        print(f"  Please type a whole number from {minimum} to {maximum}.")

def ask_choice(prompt: str, options: list[str]) -> str:
    """Keep asking until the user picks one of the options (by number or by name)."""
    while True:
        for i, option in enumerate(options, start=1):
            print(f"  {i}. {option}")
        text = input(prompt).strip().lower()
        if text.isdigit() and 1 <= int(text) <= len(options):
            return options[int(text) - 1]
        if text in options:
            return text
        print("  Invalid choice, try again.")

# Try them out
size = ask_choice("Pick a size: ", ["t3.micro", "t3.small", "m5.large"])
count = ask_int("How many? ", minimum=1, maximum=50)
print(f"You chose {count} x {size}")
