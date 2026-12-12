# Lesson 09 — Project #1: Cloud Cost Estimator CLI

🌐 **English** | [हिंदी](README.hi.md)

🎯 **Interview prep:** [Interview questions & answers](interview-questions.md) for this project

Time to build a **real program** using everything from Lessons 01–08. You'll create a command-line tool (**CLI**) where a user picks cloud servers, adds storage, and gets a monthly cost report with a budget check — the kind of quick estimate cloud engineers make before every project.

> ⚠️ The prices in this project are **examples for learning**, not real-time cloud prices. Real prices change by region and over time — always check the provider's pricing page.

## What you'll practice

| Lesson | Used for |
|---|---|
| 02 Variables & f-strings | prices, totals, formatted money (`:,.2f`) |
| 03 Strings | cleaning input with `strip()` and `lower()` |
| 04 Lists | the cart: `append`, `pop`, `enumerate` |
| 05 if / else | menu choices, budget alert levels |
| 06 Loops | the menu loop, "keep asking until valid" loops |
| 07 Dictionaries | the price catalog, each cart item |
| 08 Functions | input helpers, calculations, screens, `main()` |
| **New** | `input()`, `if __name__ == "__main__":`, `assert` |

## Files — build it step by step

| # | Step | File |
|---|---|---|
| 1 | Getting input from the user (**new**) | [`01_input_basics.py`](01_input_basics.py) |
| 2 | Step 1: the price catalog | [`02_step1_catalog.py`](02_step1_catalog.py) |
| 3 | Step 2: reusable input helpers | [`03_step2_input_helpers.py`](03_step2_input_helpers.py) |
| 4 | Step 3: calculation functions + self-checks | [`04_step3_calculations.py`](04_step3_calculations.py) |
| 5 | **The full program** | [`05_cost_estimator.py`](05_cost_estimator.py) |

Files 01, 03 and 05 ask you to type answers. Run them in a terminal:
```powershell
python lesson-09-project-cost-estimator\05_cost_estimator.py
```

---

## 1. Getting input from the user

▶️ Code: [`01_input_basics.py`](01_input_basics.py) · Run: `python lesson-09-project-cost-estimator\01_input_basics.py`

`input()` shows a message, waits for the user to type and press **Enter**, and gives back what they typed:

```python
name = input("What is your name? ")
print(f"Hello, {name}!")
```

⚠️ **`input()` always gives back text** (`str`) — even when the user types a number. You must convert it (Lesson 02):

```python
count_text = input("How many servers? ")    # '3' — text!
count = int(count_text)                     # 3 — a number
```

But what if the user types `abc`? `int("abc")` crashes the program. The safe pattern is a **"keep asking" loop** (Lessons 05 + 06):

```python
while True:
    count_text = input("How many servers (whole number)? ").strip()
    if count_text.isdigit() and int(count_text) > 0:
        count = int(count_text)
        break
    print("Please type a whole number greater than 0.")
```

`while True` loops forever — the `break` is the only way out, and it only happens when the input is valid.

For yes/no questions, clean the text before comparing:

```python
answer = input("Production? (y/n) ").strip().lower()
is_prod = answer in ("y", "yes")      # works for "Y", " yes ", "YES"...
```

### 🌍 Where is this used in real projects?
- **Cloud:** setup scripts that ask "Which region?" or "Are you sure you want to delete this? (y/n)" before doing something dangerous
- **GenAI:** a simple chatbot in the terminal: `question = input("You: ")`, send it to the AI, print the answer, repeat

---

## 2. Step 1: the price catalog

▶️ Code: [`02_step1_catalog.py`](02_step1_catalog.py) · Run: `python lesson-09-project-cost-estimator\02_step1_catalog.py`

The catalog is a **dict of dicts** (Lesson 07). The outer key is the server type; the inner dict holds its details:

```python
CATALOG = {
    "t3.micro": {"vcpu": 2, "memory_gb": 1, "price_per_hour": 0.0104},
    "m5.large": {"vcpu": 2, "memory_gb": 8, "price_per_hour": 0.096},
    ...
}
CATALOG["m5.large"]["price_per_hour"]    # 0.096
```

`show_catalog()` loops over it with `enumerate` and f-string padding to print a neat table:

```
#  Type        vCPU   RAM   $/hour
1  t3.micro       2   1GB   0.0104
2  t3.small       2   2GB   0.0208
3  t3.medium      2   4GB   0.0416
4  m5.large       2   8GB   0.0960
5  c5.xlarge      4   8GB   0.1700
```

💡 **Design idea:** all prices live in **one** place. To add a server type, you only add a line to `CATALOG` — no other code changes (see Exercise 1).

---

## 3. Step 2: reusable input helpers

▶️ Code: [`03_step2_input_helpers.py`](03_step2_input_helpers.py) · Run: `python lesson-09-project-cost-estimator\03_step2_input_helpers.py`

The program asks many questions. Instead of writing a "keep asking" loop every time, we write **two helper functions** (Lesson 08) and reuse them everywhere:

| Function | Keeps asking until... | Returns |
|---|---|---|
| `ask_int(prompt, minimum, maximum)` | a whole number in the range | `int` |
| `ask_choice(prompt, options)` | a valid option, typed as a **number or a name** | the chosen option (`str`) |

```python
def ask_int(prompt: str, minimum: int = 1, maximum: int = 1000) -> int:
    while True:
        text = input(prompt).strip()
        if text.isdigit() and minimum <= int(text) <= maximum:
            return int(text)          # return also ends the loop
        print(f"  Please type a whole number from {minimum} to {maximum}.")
```

💡 `return` inside a loop exits **both** the loop and the function — no `break` needed.

---

## 4. Step 3: calculation functions + self-checks

▶️ Code: [`04_step3_calculations.py`](04_step3_calculations.py) · Run: `python lesson-09-project-cost-estimator\04_step3_calculations.py`

The maths lives in **pure functions** — no `input()`, no `print()`. They only take values and return a result:

```python
HOURS = {"prod": 730, "dev": 220}       # dev servers run only in working hours

def item_monthly_cost(catalog, item):
    price = catalog[item["type"]]["price_per_hour"]
    return price * item["count"] * HOURS[item["env"]]
```

Because they don't ask for input, we can **test them with sample data** in a second:

```python
assert round(item_monthly_cost(CATALOG, cart[0]), 2) == 140.16   # 0.096 × 2 × 730
```

**`assert`** checks that something is `True`. If it's `False`, the program stops with an `AssertionError` — so a broken formula is caught immediately. If all checks pass, nothing happens and you see `All checks passed`.

💡 **Design idea:** keep **logic** (calculations) separate from **input/output** (questions and printing). Logic that doesn't depend on typing is easy to test, reuse and trust.

---

## 5. The full program

▶️ Code: [`05_cost_estimator.py`](05_cost_estimator.py) · Run: `python lesson-09-project-cost-estimator\05_cost_estimator.py`

**How the file is organised** (top to bottom):

| Section | What's in it |
|---|---|
| Settings | `CATALOG`, `HOURS`, `STORAGE_PRICE_PER_GB`, `MENU` (constants) |
| Input helpers | `ask_int()`, `ask_choice()` |
| Calculations | `item_monthly_cost()`, `storage_monthly_cost()`, `total_monthly_cost()` |
| Screens | `show_cart()`, `add_servers()`, `remove_item()`, `show_report()` |
| Main program | `main()` — asks for the budget, then runs the menu loop |

**The menu loop** in `main()` is a `while True` loop with `if` / `elif` for each choice, and `break` on "Exit":

```
Menu:
  1. add servers
  2. set storage
  3. view cart
  4. remove an item
  5. cost report
  6. exit
Choose:
```

**A sample session:** budget `300` → add `2 x m5.large` for `prod` → add `3 x t3.small` for `dev` → storage `100` GB → cost report:

```
==============================================
           MONTHLY CLOUD COST REPORT
==============================================
  1. 2 x m5.large (prod)      $  140.16/month
  2. 3 x t3.small (dev)       $   13.73/month
     Storage: 100 GB          $    8.00/month
----------------------------------------------
  Monthly total : $    161.89
  Yearly total  : $  1,942.66
  Biggest item  : m5.large (87% of the bill)
  Within budget: 54% of $300
==============================================
```

The report also shows **"Budget warning"** at 80% or more, and **"BUDGET EXCEEDED"** above 100%. Try adding more servers to see them!

**The last two lines of the file:**

```python
if __name__ == "__main__":
    main()
```

Every Python file has a built-in variable `__name__`. When you **run** the file directly, it's `"__main__"`, so `main()` starts. When another file **imports** this one (you'll learn imports in Lesson 13), `__name__` is the file's name, so `main()` does **not** start — the other file can reuse the functions without the menu popping up. Every professional Python script ends this way.

### 🌍 Where is this used in real projects?
- **Cloud:** teams build small CLIs exactly like this for cost estimates, server setup, or cleanup tasks — the structure (constants → helpers → logic → screens → `main()`) is the same at any size
- **GenAI:** a terminal chatbot has the same shape: a `while True` loop, `input()` for the question, a function that calls the AI, `break` when the user types "exit"

---

## ⚠️ Common mistakes

### 1. Doing math on `input()` without converting
```python
❌ count = input("How many? ")     # user types 2
print(count * 0.5)
```
```
TypeError: can't multiply sequence by non-int of type 'float'
```
```python
✅ count = int(input("How many? "))
```

### 2. Converting without checking — the program crashes on bad input
```python
❌ count = int(input("How many? "))    # user types abc
```
```
ValueError: invalid literal for int() with base 10: 'abc'
```
✅ Use a "keep asking" loop with `isdigit()` (like `ask_int()`). You'll learn another way, `try` / `except`, in Lesson 12.

### 3. A decimal where a whole number is expected
```python
❌ gb = int("3.5")
```
```
ValueError: invalid literal for int() with base 10: '3.5'
```
✅ Tell the user what to type ("whole number") and check with `isdigit()`, or use `float()` if decimals are allowed.

### 4. Not cleaning the input 🔴 (no error, choice not recognised!)
```python
❌ answer = input("Continue? ")     # user types " Yes"
if answer == "yes":                # False!
```
```python
✅ answer = input("Continue? ").strip().lower()
```

### 5. Looking up a catalog key with the wrong case
```python
❌ CATALOG["T3.SMALL"]
```
```
KeyError: 'T3.SMALL'
```
✅ `.lower()` the input before using it as a key — or let the user pick by number, like `ask_choice()` does.

### 6. A `while True` loop without a way out 🔴 (no error, never ends!)
```python
❌ while True:
    choice = input("Choose: ")
    # no break anywhere
```
✅ Always have an "Exit" option that runs `break`. If you get stuck, press **Ctrl + C**.

### 7. Forgetting `if __name__ == "__main__":` 🔴 (no error, surprise later!)
If you call `main()` at the top level without the guard, the menu starts **whenever another file imports** this one. Always wrap it in the guard.

---

## 🏋️ Exercises — extend the project

Each exercise adds a feature. The solutions are short, standalone files that show just the change, so you can then add it to your own copy of `05_cost_estimator.py`.

### Exercise 1 — New server types 🟢 Easy
Add two server types to the catalog: `r5.large` (2 vCPU, 16 GB, `0.126`/hour) and `g4dn.xlarge` (4 vCPU, 16 GB, `0.526`/hour — a GPU server used for AI). Run the estimator and check they appear in the menu. Notice that **no other code** had to change.

✅ Solution: [`solutions/ex1_new_instance_type.py`](solutions/ex1_new_instance_type.py)

### Exercise 2 — Daily, monthly and yearly columns 🟢 Easy
Change `show_cart()` so every item shows its daily (monthly ÷ 30), monthly and yearly cost:
```
Item                      Daily    Monthly      Yearly
2 x m5.large (prod)        4.67     140.16    1,681.92
3 x t3.small (dev)         0.46      13.73      164.74
```
✅ Solution: [`solutions/ex2_yearly_and_daily.py`](solutions/ex2_yearly_and_daily.py)

### Exercise 3 — Bulk discount 🟡 Medium
Add a discount on servers: **10 or more** servers in total → 10% off, **20 or more** → 15% off. Write `discount_rate(total_servers)` and use it. For 4 × m5.large (prod) + 8 × t3.small (dev):
```
Servers in cart : 12
Before discount : $316.93
Discount        : 10%
After discount  : $285.24
```
✅ Solution: [`solutions/ex3_bulk_discount.py`](solutions/ex3_bulk_discount.py)

### Exercise 4 — Region pricing 🟡 Medium
Prices differ by region. Add `REGION_MULTIPLIER = {"us-east-1": 1.00, "ap-south-1": 1.06, "eu-west-1": 1.10}` (example values), add a `"region"` to each cart item, and multiply the cost. Then find the cheapest region for 2 × m5.large (prod):
```
us-east-1   $  140.16/month
ap-south-1  $  148.57/month
eu-west-1   $  154.18/month
Cheapest region: us-east-1
```
💡 Hint: `item | {"region": region}` creates a copy of the item with the region added (dict merge from Lesson 07).

✅ Solution: [`solutions/ex4_region_pricing.py`](solutions/ex4_region_pricing.py)

### Exercise 5 — Ask an AI for cost-saving tips 🔴 Hard
Write `build_advice_messages(cart, budget)` that returns the **AI chat messages** you'd send to get cost-saving advice: a system message asking for exactly 3 specific tips, and a user message containing a summary of the cart and the budget. For 3 × c5.xlarge (prod), 4 × m5.large (dev), 2 × t3.small (prod) and a $400 budget:
```
[system]
You are a cloud cost expert. Give exactly 3 short, specific tips to reduce cost. Mention the server type in each tip.

[user]
Here is my planned cloud setup:
- 3 x c5.xlarge (prod): $372.30/month
- 4 x m5.large (dev): $84.48/month
- 2 x t3.small (prod): $30.37/month
Total: $487.15/month, budget: $400.00/month
How can I save money?
```
💡 You'll send messages like these to a real AI model in Lesson 22 (Amazon Bedrock).

✅ Solution: [`solutions/ex5_ai_advice_prompt.py`](solutions/ex5_ai_advice_prompt.py)

---

## 🎉 Phase 1 complete!

You can now write real Python programs: store and organise data, make decisions, repeat work, split code into functions, and talk to the user. Next, you'll connect your programs to the **real world** — files, JSON/YAML configs, and web APIs.

➡️ **Next:** Lesson 10 — Working with files
