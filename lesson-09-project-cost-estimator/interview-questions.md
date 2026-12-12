# Lesson 09 — Interview Questions & Answers

🌐 **English** | [हिंदी](interview-questions.hi.md) · ⬅️ [Back to lesson](README.md)

Levels: 🟢 Basic · 🟡 Intermediate · 🔴 Tricky

These questions are about `input()`, program design, and the kind of "walk me through your project" questions interviewers ask.

---

### 1. What type does `input()` return? 🟢

<details>
<summary>👀 Show answer</summary>

Always a **string** (`str`), even if the user types a number. Convert it with `int()` or `float()` before doing math.

</details>

---

### 2. How do you safely read a whole number from the user? 🟡

<details>
<summary>👀 Show answer</summary>

Use a loop that keeps asking until the input is valid:
```python
while True:
    text = input("Count: ").strip()
    if text.isdigit():
        count = int(text)
        break
    print("Please type a whole number.")
```
Another common way is `try` / `except ValueError` around `int(text)` (Lesson 12).

</details>

---

### 3. Why do we use `.strip().lower()` on user input? 🟢

<details>
<summary>👀 Show answer</summary>

Users type extra spaces and mixed case (`" Yes"`, `"YES"`). Cleaning the input makes comparisons reliable: `" Yes".strip().lower() == "yes"`.

</details>

---

### 4. What does `while True:` mean? Isn't it dangerous? 🟡

<details>
<summary>👀 Show answer</summary>

It's a loop that runs until a `break` (or `return`) stops it. It's safe and common for menus and "keep asking" loops **as long as** there is always a clear way out. Without one, it's an infinite loop.

</details>

---

### 5. What does `if __name__ == "__main__":` do? 🟡

<details>
<summary>👀 Show answer</summary>

`__name__` is `"__main__"` only when the file is **run directly**. When the file is **imported**, `__name__` is the module's name. The guard makes `main()` run only when you run the file, so other files can import and reuse its functions without starting the program.

</details>

---

### 6. Why put the program in a `main()` function instead of the top level? 🟡

<details>
<summary>👀 Show answer</summary>

- Keeps variables **local**, not global
- Makes the starting point of the program obvious
- Works with the `__name__` guard, so the file can be imported safely
- Makes the program easier to test

</details>

---

### 7. What does `assert` do? 🟢

<details>
<summary>👀 Show answer</summary>

`assert condition` does nothing if the condition is `True`, and stops the program with an `AssertionError` if it's `False`. It's a quick way to check that your code works as expected:
```python
assert round(monthly_cost(0.1, 730), 2) == 73.0
```

</details>

---

### 8. Should you use `assert` to validate user input? 🔴

<details>
<summary>👀 Show answer</summary>

No. `assert` statements can be **turned off** (running Python with `-O` skips them), and they crash the program instead of helping the user. Use `if` checks (or `try` / `except`) for input validation; use `assert` for checking your own code's assumptions and in tests.

</details>

---

### 9. Why separate calculations from input and output? 🟡

<details>
<summary>👀 Show answer</summary>

Pure calculation functions (no `input()`, no `print()`) can be **tested automatically** with sample data, **reused** in other programs (a web app, a report, an AI tool), and **trusted** because their result depends only on their arguments.

</details>

---

### 10. Why store prices in a dictionary instead of `if`/`elif`? 🟡

<details>
<summary>👀 Show answer</summary>

A dict keeps **data separate from logic**. Adding a server type means adding one line of data, not editing code in several places. It also makes it easy to loop over all options (to show a menu) and later to load the prices from a file or an API.

</details>

---

### 11. Why use constants like `HOURS_PER_MONTH = 730`? 🟢

<details>
<summary>👀 Show answer</summary>

- The name explains the number (no "magic numbers")
- If it changes, you update **one** line
- `UPPER_CASE` signals that it shouldn't change while the program runs

</details>

---

### 12. Is `float` good for money? 🔴

<details>
<summary>👀 Show answer</summary>

Floats can have tiny rounding errors (`0.1 + 0.2` is `0.30000000000000004`). For estimates and display (with `:.2f`), floats are fine. For real billing or accounting, use the `decimal` module (`Decimal("0.10")`) or store amounts in cents as integers.

</details>

---

### 13. What is a CLI? 🟢

<details>
<summary>👀 Show answer</summary>

A **Command-Line Interface**: a program you use by typing in a terminal instead of clicking buttons. Tools like `git`, `aws`, `gcloud` and `kubectl` are CLIs.

</details>

---

### 14. How would you make this program accept options like `--budget 300` instead of asking? 🔴

<details>
<summary>👀 Show answer</summary>

Use the `argparse` module from the standard library to read command-line arguments:
```python
import argparse
parser = argparse.ArgumentParser()
parser.add_argument("--budget", type=int, required=True)
args = parser.parse_args()
print(args.budget)
```
That's how tools like `aws` and `kubectl` read their options. (You'll use it in Project #2.)

</details>

---

### 15. What is DRY? Where does this project follow it? 🟢

<details>
<summary>👀 Show answer</summary>

**Don't Repeat Yourself.** The project writes the "keep asking" logic once in `ask_int()` / `ask_choice()` and reuses it for every question, and the cost formula once in `item_monthly_cost()`.

</details>

---

## 🌍 Real-world scenario questions

### 16. "Walk me through a project you built." How would you describe this one? 🟡

<details>
<summary>👀 Show answer</summary>

A good structure: **problem → design → result → next steps**.
> "I built a CLI that estimates monthly cloud costs. The price catalog is a dict, so adding a server type is one line of data. Input is validated with reusable helper functions, so the program never crashes on bad input. Calculations are pure functions checked with `assert`, kept separate from the input/output code. The report shows totals, the biggest cost driver and a budget alert. Next, I'd load real prices from the cloud provider's pricing API and add command-line arguments with `argparse`."

</details>

### 17. A user types `abc` for the server count and the script crashes. How do you fix it? 🟢

<details>
<summary>👀 Show answer</summary>

Validate before converting — wrap the question in a "keep asking" loop that checks `text.isdigit()` (or catch `ValueError` with `try` / `except`).

</details>

### 18. Prices change every month. How would you avoid editing the code each time? 🟡

<details>
<summary>👀 Show answer</summary>

Move the catalog out of the code into a **config file** (JSON or YAML — Lesson 11), or fetch prices from the provider's **pricing API** (Lesson 14). The code then reads the data at startup and stays unchanged.

</details>

### 19. How could AI make this tool more useful? 🟡

<details>
<summary>👀 Show answer</summary>

Send the cart summary to an AI model with a prompt asking for cost-saving tips (Exercise 5) — for example, "switch dev servers to smaller types" or "use reserved/committed-use pricing for steady production load". The program builds the messages; the AI returns suggestions to show the user.

</details>
