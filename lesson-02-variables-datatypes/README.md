# Lesson 02 — Variables, Data Types & f-strings

🌐 **English** | [हिंदी](README.hi.md)

🎯 **Interview prep:** [Interview questions & answers](interview-questions.md) for this lesson

Each topic has its own file. Run them one by one, in order:

| # | Topic | File |
|---|---|---|
| 1 | Variables | [`01_variables.py`](01_variables.py) |
| 2 | Data types | [`02_data_types.py`](02_data_types.py) |
| 3 | Math | [`03_math.py`](03_math.py) |
| 4 | Type conversion | [`04_type_conversion.py`](04_type_conversion.py) |
| 5 | f-strings | [`05_f_strings.py`](05_f_strings.py) |
| 6 | Naming rules | [`06_naming_rules.py`](06_naming_rules.py) |
| 7 | Real-world example | [`07_real_world_example.py`](07_real_world_example.py) |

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

### 🌍 Where is this used in real projects?
Variables keep settings in one place, so you don't type the same value again and again.

- **Cloud:** region, bucket name, server name
  ```python
  region = "ap-south-1"
  bucket_name = "my-app-logs"
  ```
- **GenAI:** which AI model to use, and the user's question
  ```python
  model_name = "my-ai-model"
  user_question = "Summarize this log file"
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

### 🌍 Where is this used in real projects?
| Type | Cloud example | GenAI example |
|---|---|---|
| `str` | server ID, file path, region | the prompt you send to the AI, the AI's answer |
| `int` | number of servers, retry count | `max_tokens` (max length of the AI's answer) |
| `float` | cost per hour, CPU usage `0.75` | `temperature = 0.7` (how creative the AI is) |
| `bool` | `encryption_enabled = True` | `stream = False` (show the answer word by word or all at once) |

💡 Cloud and AI services need the **correct type**. Send `"0.7"` (text) where `0.7` (float) is expected and you get an error.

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

### 🌍 Where is this used in real projects?
- **Cloud:**
  - Monthly server cost: `cost_per_hour * 24 * 30`
  - Disk usage %: `used_gb / total_gb * 100`
  - Batches: 1000 files in groups of 100 → `1000 // 100` = 10 batches
- **GenAI:**
  - AI cost: `(tokens_used / 1000) * price_per_1k_tokens`
  - Splitting a big document into small pieces (chunks): `total_characters // chunk_size`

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

### 🌍 Where is this used in real projects?
This is one of the most used topics in real code. Values from **settings, config files, command-line input and web services often arrive as text**.

- **Cloud:** apps get settings from *environment variables* (you'll learn them later). They are always text:
  ```python
  replicas_text = "3"            # came from a setting, so it is text
  replicas = int(replicas_text)  # convert before doing math
  ```
- **GenAI:** an AI always answers in text. Ask it *"rate this from 1 to 10"* and you get `"8"`, not `8`. Use `int()` before comparing or adding.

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

### 🌍 Where is this used in real projects?
- **Cloud:**
  - Resource names: `f"{env}-{app}-bucket"` → `prod-payments-bucket`
  - Log messages: `f"Deployed {app} version {version}"`
  - Cost reports: `f"Monthly cost: ${cost:,.2f}"` → `Monthly cost: $1,234.50`
  - File paths in cloud storage: `f"s3://{bucket}/logs/{date}/app.log"`
- **GenAI:** **building prompts** — the most common use of f-strings in AI apps:
  ```python
  prompt = f"You are a cloud expert. Explain this error in simple words: {error_message}"
  ```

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

### 🌍 Where is this used in real projects?
- **Constants** hold settings that don't change while the program runs:
  `MAX_RETRIES = 3`, `DEFAULT_REGION = "ap-south-1"`, `MODEL_NAME = "my-ai-model"`, `MAX_TOKENS = 500`
- **Good names** matter in teams: everyone understands `server_count`, nobody understands `sc`. Code reviews in real companies check this.

---

## 7. Real-world example: everything together

▶️ Code: [`07_real_world_example.py`](07_real_world_example.py) · Run: `python lesson-02-variables-datatypes\07_real_world_example.py`

A small script that prepares a request to an AI model about cloud errors. It uses **every topic from this lesson**:

| Topic | Line in the code |
|---|---|
| Constants | `MAX_TOKENS = 500` |
| Variables + types | `region = "ap-south-1"`, `auto_restart = True` |
| Type conversion | `error_count = int(error_count_text)` |
| Math | `max_cost = (MAX_TOKENS / 1000) * PRICE_PER_1K_TOKENS` |
| f-strings | `prompt = f"The service {service} in {region} had {error_count} errors..."` |

Output:
```
Bucket name : prod-payments-api-logs
Auto restart: True
Prompt      : The service payments-api in ap-south-1 had 12 errors in the last hour. Suggest next steps.
Model       : my-ai-model, max cost per request: $0.0075
```
We are not calling a real AI yet — that comes in a later lesson. But the code that prepares the request looks exactly like this.

---

## ⚠️ Common mistakes

### 1. Joining text and a number with `+`
```python
❌ print("Total: " + 62.5)
```
```
TypeError: can only concatenate str (not "float") to str
```
```python
✅ print(f"Total: {62.5}")
```
`+` can't join text and numbers. Use an f-string (or `str(62.5)`).

### 2. Doing math on a number stored as text
```python
❌ age = "20"
print(age + 1)
```
```
TypeError: can only concatenate str (not "int") to str
```
```python
✅ age = int("20")
print(age + 1)
```
Convert text to a number with `int()` or `float()` first.

### 3. `int()` on text with a decimal point
```python
❌ int("3.5")
```
```
ValueError: invalid literal for int() with base 10: '3.5'
```
```python
✅ int(float("3.5"))
```
Convert to `float` first, then to `int`.

### 4. Lowercase `true` / `false`
```python
❌ in_stock = true
```
```
NameError: name 'true' is not defined. Did you mean: 'True'?
```
```python
✅ in_stock = True
```
`True` and `False` always start with a capital letter.

### 5. Variable name starting with a number
```python
❌ 2price = 5
```
```
SyntaxError: invalid decimal literal
```
```python
✅ price2 = 5
```
Names can contain numbers, but not at the start.

### 6. Space in a variable name
```python
❌ total price = 5
```
```
SyntaxError: invalid syntax
```
```python
✅ total_price = 5
```
Use `_` instead of spaces.

### 7. Using a variable before creating it
```python
❌ print(f"Total: {total}")
total = 100
```
```
NameError: name 'total' is not defined
```
```python
✅ total = 100
print(f"Total: {total}")
```
Python runs top to bottom. Create the variable first, then use it.

### 8. The silent bug: no error, wrong answer 🔴
```python
replicas = "5"
print(replicas * 2)     # prints 55, not 10!
```
`"5" * 2` repeats the text, so there is **no error**, just a wrong result. These bugs are the hardest to find. Always convert values that arrive as text: `int(replicas) * 2` → `10`.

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

## 🏋️ Exercises

Create each file inside the `lesson-02-variables-datatypes` folder and run it. Try first, then check the solution.

### Exercise 1 — Shopping bill 🟢 Easy
Create `ex1_bill.py` with `item_name` (text, e.g. `"Pen"`), `quantity` (whole number, e.g. `5`) and `price_per_item` (decimal number, e.g. `12.5`). Calculate the total in code and print:
```
You bought 5 Pen. Total price: 62.50
```
✅ Solution: [`solutions/ex1_bill.py`](solutions/ex1_bill.py)

### Exercise 2 — Temperature converter 🟢 Easy
Create `ex2_temperature.py`. Store `celsius = 36.6`, convert it with the formula `F = C × 9 / 5 + 32`, and print with 2 decimals:
```
36.6°C = 97.88°F
```
✅ Solution: [`solutions/ex2_temperature.py`](solutions/ex2_temperature.py)

### Exercise 3 — Cloud server cost 🟡 Medium
Create `ex3_server_cost.py`. One server costs `0.0416` dollars per hour, you run `3` servers, and a month has `730` hours (make this a **constant**). Print the monthly and yearly cost with commas and 2 decimals:
```
Monthly cost for 3 servers: $91.10
Yearly cost: $1,093.25
```
✅ Solution: [`solutions/ex3_server_cost.py`](solutions/ex3_server_cost.py)

### Exercise 4 — Job runtime converter 🟡 Medium
Create `ex4_time_converter.py`. A job ran for `135` minutes. Use `//` and `%` to print it in hours and minutes:
```
The job took 2 hours and 15 minutes
```
✅ Solution: [`solutions/ex4_time_converter.py`](solutions/ex4_time_converter.py)

### Exercise 5 — AI request cost estimator 🔴 Hard
Create `ex5_ai_cost.py`. These values arrive **as text**: `input_tokens_text = "1200"`, `output_tokens_text = "350"`, `requests_per_day_text = "1000"`. Prices (constants): input `0.003` and output `0.015` dollars per 1000 tokens; a month has `30` days.
Calculate the cost of one request, the monthly cost, and what share of each request's cost comes from output tokens. Print:
```
Cost per request : $0.00885
Monthly cost     : $265.50
Output share     : 59.3%
```
✅ Solution: [`solutions/ex5_ai_cost.py`](solutions/ex5_ai_cost.py)
