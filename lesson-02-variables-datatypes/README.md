# Lesson 02 — Variables, Data Types & f-strings

🌐 **English** | [हिंदी](README.hi.md)

Each topic has its own file. Run them one by one, in order:

| # | Topic | File |
|---|---|---|
| 1 | Variables | [`01_variables.py`](01_variables.py) |
| 2 | Data types | [`02_data_types.py`](02_data_types.py) |
| 3 | Math | [`03_math.py`](03_math.py) |
| 4 | Type conversion | [`04_type_conversion.py`](04_type_conversion.py) |
| 5 | f-strings | [`05_f_strings.py`](05_f_strings.py) |
| 6 | Naming rules | [`06_naming_rules.py`](06_naming_rules.py) |

```powershell
python lesson-02-variables-datatypes\01_variables.py
```
After running each file, read its section below and match the output with the code.

---

## 1. What is a variable?

▶️ Code: [`01_variables.py`](01_variables.py) · Run: `python lesson-02-variables-datatypes\01_variables.py`

A variable is like a **box with a name label**. You put a value inside, and later you use the name to get the value back.

```python
product = "Notebook"
```

Read it from right to left: *take the value `"Notebook"` and put it in a box called `product`.*
Here `=` does **not** mean "is equal to" — it means **"store this"**.

A variable's value can change. The new value replaces the old one:

```python
quantity = 3
quantity = 4      # the box now holds 4; the 3 is gone
```

---

## 2. Data types — what kind of value is it?

▶️ Code: [`02_data_types.py`](02_data_types.py) · Run: `python lesson-02-variables-datatypes\02_data_types.py`

Python remembers the **type** of every value. The 4 types you will use most:

| Type | Meaning | Example |
|---|---|---|
| `str` (string) | Text — **always inside quotes** | `"Notebook"` |
| `int` (integer) | Whole number, no decimal point | `3` |
| `float` | Number with a decimal point | `49.5` |
| `bool` (boolean) | Only two values: `True` or `False` | `True` |

`type()` tells you which type a value is:

```python
print(price, type(price))    # 49.5 <class 'float'>
```

⚠️ `"3"` and `3` are different: the first is text, the second is a number.
⚠️ `True` and `False` need a capital first letter. `true` gives an error.

---

## 3. Doing math

▶️ Code: [`03_math.py`](03_math.py) · Run: `python lesson-02-variables-datatypes\03_math.py`

```python
total = quantity * price     # 4 × 49.5 = 198.0
```

| Symbol | Operation | Example | Result |
|---|---|---|---|
| `+` | Add | `7 + 2` | 9 |
| `-` | Subtract | `7 - 2` | 5 |
| `*` | Multiply | `7 * 2` | 14 |
| `/` | Divide (always gives a float) | `7 / 2` | 3.5 |
| `//` | Divide and drop the decimal part | `7 // 2` | 3 |
| `%` | Remainder (what is left over) | `7 % 2` | 1 |
| `**` | Power | `2 ** 3` | 8 (2 × 2 × 2) |

💡 A common use of `%`: if `number % 2` is `0`, the number is even.

---

## 4. Type conversion — changing one type into another

▶️ Code: [`04_type_conversion.py`](04_type_conversion.py) · Run: `python lesson-02-variables-datatypes\04_type_conversion.py`

When a user types something, or a program reads a file, numbers arrive as **text (`str`)**. You must convert them before doing math:

```python
age_text = "20"             # this is text
age_number = int(age_text)  # now it is a number
print(age_number + 1)       # 21 ✅
```

Without converting:

```python
print(age_text + 1)   # ❌ TypeError: you can't add text and a number
```

| Function | What it does | Example → Result |
|---|---|---|
| `int()` | Makes a whole number | `int("20")` → `20` · `int(9.99)` → `9` (cuts the decimal, does not round) |
| `float()` | Makes a decimal number | `float("3.75")` → `3.75` |
| `str()` | Makes text | `str(100)` → `"100"` |

---

## 5. f-strings — putting values inside text

▶️ Code: [`05_f_strings.py`](05_f_strings.py) · Run: `python lesson-02-variables-datatypes\05_f_strings.py`

Put an `f` before the quotes and write variables inside `{ }`:

```python
print(f"You bought {quantity} x {product}")
# You bought 4 x Notebook
```

You can even do math inside the braces:

```python
print(f"Math inside braces: {quantity * price}")   # 198.0
```

**Formatting** — add `:` and a format code after the value:

| You write | Meaning | Output |
|---|---|---|
| `{total:.2f}` | Exactly 2 digits after the decimal point | `198.00` |
| `{1234567.891:,.2f}` | Comma separators + 2 decimals | `1,234,567.89` |
| `{0.856:.1%}` | Show as a percentage with 1 decimal | `85.6%` |

💡 `:.2f` is the one you'll use most — perfect for prices.

---

## 6. Rules for naming variables

▶️ Code: [`06_naming_rules.py`](06_naming_rules.py) · Run: `python lesson-02-variables-datatypes\06_naming_rules.py`

- ✅ Use lowercase words joined by underscores: `total_price`, `first_name`
- ❌ A name cannot start with a number: `2price = 5` → error
- ❌ No spaces: `total price = 5` → error
- ⚠️ Names are case-sensitive: `price` and `Price` are two different variables
- 💡 Choose names that explain the value: `price_per_item` is better than `p`
- 🔒 Values that should never change are written in CAPITALS (called **constants**):

```python
TAX_RATE = 0.18
print(f"Tax: {total * TAX_RATE:.2f}")    # Tax: 35.64
```

---

## Quick recap

| Concept | Example |
|---|---|
| Create a variable | `quantity = 3` |
| Check a type | `type(quantity)` |
| Math | `total = quantity * price` |
| Convert text to number | `int("20")`, `float("3.75")` |
| f-string | `f"Total: {total:.2f}"` |
| Constant | `TAX_RATE = 0.18` |

---

## Exercise 1 — Shopping bill

Create a new file `bill.py` in this folder with these variables:
- `item_name` (text), e.g. `"Pen"`
- `quantity` (whole number), e.g. `5`
- `price_per_item` (decimal number), e.g. `12.5`

Using an f-string, print:

```
You bought 5 Pen. Total price: 62.50
```

**Bonus:** calculate the total in code — don't type `62.50` yourself.

Run it:

```powershell
python lesson-02-variables-datatypes\bill.py
```

_Try it yourself first — the solution will be added later._
