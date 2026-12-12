# Lesson 05 — if / else: Making Decisions

🌐 **English** | [हिंदी](README.hi.md)

🎯 **Interview prep:** [Interview questions & answers](interview-questions.md) for this lesson

Until now, every line of your code ran, top to bottom. Real programs need to **decide**: *if* the CPU is too high, send an alert; *if* the environment is production, use bigger servers; *if* the AI's answer is empty, ask again. This lesson teaches you how your code makes decisions.

Each topic has its own file. Run them one by one, in order:

| # | Topic | File |
|---|---|---|
| 1 | Comparison operators | [`01_comparisons.py`](01_comparisons.py) |
| 2 | `if` and `else` | [`02_if_else.py`](02_if_else.py) |
| 3 | `elif` for more choices | [`03_elif.py`](03_elif.py) |
| 4 | `and`, `or`, `not` | [`04_and_or_not.py`](04_and_or_not.py) |
| 5 | Checking values safely | [`05_checking_values.py`](05_checking_values.py) |
| 6 | Nested `if` and the one-line `if` | [`06_nested_and_short_if.py`](06_nested_and_short_if.py) |
| 7 | Real-world example | [`07_real_world_example.py`](07_real_world_example.py) |

```powershell
python lesson-05-if-else\01_comparisons.py
```
After running each file, read its section below and match the output with the code.

---

## 1. Comparison operators

▶️ Code: [`01_comparisons.py`](01_comparisons.py) · Run: `python lesson-05-if-else\01_comparisons.py`

A comparison asks a yes/no question. The answer is always **`True` or `False`** (a `bool`, from Lesson 02):

| Operator | Meaning | Example (`cpu = 85`) | Result |
|---|---|---|---|
| `>` | greater than | `cpu > 80` | `True` |
| `<` | less than | `cpu < 80` | `False` |
| `>=` | greater than or equal | `cpu >= 85` | `True` |
| `<=` | less than or equal | `cpu <= 50` | `False` |
| `==` | equal to | `cpu == 85` | `True` |
| `!=` | not equal to | `cpu != 85` | `False` |

⚠️ `=` **stores** a value. `==` **compares** two values. Mixing them up is the most common beginner mistake.

Strings can be compared too, and it's **case-sensitive**: `"prod" == "PROD"` is `False`.

You can store the answer in a variable, and check a range in one go:

```python
is_high = cpu > 80      # True
50 <= cpu <= 90         # True: is cpu between 50 and 90?
```

### 🌍 Where is this used in real projects?
- **Cloud:** `cpu > 80`, `disk_free_gb < 10`, `status_code == 200` (200 means a web request worked), `env != "prod"`
- **GenAI:** `len(prompt) > max_length`, `tokens_used >= token_limit`, `confidence >= 7`

---

## 2. `if` and `else`

▶️ Code: [`02_if_else.py`](02_if_else.py) · Run: `python lesson-05-if-else\02_if_else.py`

`if` runs the indented lines **only when the condition is `True`**:

```python
if cpu > 90:
    print("CPU is very high!")
    print("Consider adding a server.")

print("This line always runs (it is not indented).")
```

`if` / `else` — **exactly one** of the two blocks always runs:

```python
if disk_used_percent > 80:
    print("Disk almost full")
else:
    print("Disk is fine")
```

**The 3 rules:**
1. The `if` line ends with a **colon** `:`
2. The lines inside are **indented** — 4 spaces is the standard (VS Code adds them when you press Tab)
3. `else` has no condition, and also ends with `:`

💡 **Indentation** (the spaces at the start of a line) is how Python knows which lines belong inside the `if`. Other languages use `{ }`; Python uses spaces. This is why Lesson 01 warned you about extra spaces.

### 🌍 Where is this used in real projects?
- **Cloud:** `if disk > 80:` send an alert, `else:` do nothing
- **Cloud:** `if status_code == 200:` the request worked, `else:` log the error
- **GenAI:** `if answer:` show it to the user, `else:` show "Please try again"

---

## 3. `elif` for more choices

▶️ Code: [`03_elif.py`](03_elif.py) · Run: `python lesson-05-if-else\03_elif.py`

`elif` means "else if". Use it when there are **more than two** possible paths:

```python
if cpu > 90:
    status = "CRITICAL"
elif cpu > 75:
    status = "WARNING"
elif cpu > 50:
    status = "NORMAL"
else:
    status = "LOW"
```

Python checks **from top to bottom** and runs **only the first block that is `True`**. Everything after it is skipped.

⚠️ **Order matters.** With `cpu = 78`, if `cpu > 50` were checked first, it would match and the result would be `NORMAL` — wrong. Always check the **strictest** condition first.

### 🌍 Where is this used in real projects?
- **Cloud:** alert levels (`CRITICAL` / `WARNING` / `OK`), server size per environment (`prod` → large, `staging` → medium, else small)
- **Cloud:** web status codes: `200` → OK, `404` → not found, `500` → server error
- **GenAI:** choose what to do with a user's request: question → send to AI, file upload → process the file, else → show help

---

## 4. `and`, `or`, `not`

▶️ Code: [`04_and_or_not.py`](04_and_or_not.py) · Run: `python lesson-05-if-else\04_and_or_not.py`

| Operator | `True` when... | Example |
|---|---|---|
| `and` | **both** sides are `True` | `cpu > 80 and memory > 80` |
| `or` | **at least one** side is `True` | `cpu > 80 or memory > 80` |
| `not` | the value is `False` (it flips it) | `not maintenance_mode` |

| | Result |
|---|---|
| `True and True` | `True` |
| `True and False` | `False` |
| `True or False` | `True` |
| `False or False` | `False` |
| `not True` | `False` |

Combine them, and **use brackets** to make the meaning clear:

```python
if env == "prod" and (cpu > 80 or memory > 80):
    print("Alert the on-call team!")
```

### 🌍 Where is this used in real projects?
- **Cloud:** alert only in production: `env == "prod" and cpu > 90`
- **Cloud:** a server is unhealthy if **any** check fails: `cpu > 90 or memory > 90 or disk > 90`
- **GenAI:** block an answer if it contains **any** sensitive word: `"password" in text or "secret" in text`

---

## 5. Checking values safely

▶️ Code: [`05_checking_values.py`](05_checking_values.py) · Run: `python lesson-05-if-else\05_checking_values.py`

Now you can fix several mistakes from earlier lessons by **checking first**:

**`in` / `not in`** — is the value allowed?

```python
VALID_ENVS = ("dev", "staging", "prod")
if env in VALID_ENVS:
    ...
```

**Check before removing** (Lesson 04 mistake):

```python
if "web-9" in servers:
    servers.remove("web-9")
```

**Check before converting** (Lesson 02 mistake):

```python
if replicas_text.isdigit():
    replicas = int(replicas_text)
```

**Truthy and falsy** — empty values count as `False`, so you can check them directly:

| Falsy (counts as `False`) | Truthy (counts as `True`) |
|---|---|
| `""` (empty text), `0`, `0.0`, `[]`, `()`, `None`, `False` | almost everything else: `"hi"`, `5`, `["a"]` |

```python
if ai_answer:          # same as: if ai_answer != ""
    print("Got an answer")

if not queue:          # True when the list is empty
    print("No jobs waiting")
```

**`None`** means "no value yet". Check it with `is None`:

```python
if api_key is None:
    print("API key is missing")
```

### 🌍 Where is this used in real projects?
- **Cloud:** reject unknown environments or regions before creating anything: `if region not in ALLOWED_REGIONS:`
- **Cloud:** stop early if a required setting is missing: `if db_password is None:`
- **GenAI:** an AI call can return an **empty** answer — always check `if not answer:` before using it

---

## 6. Nested `if` and the one-line `if`

▶️ Code: [`06_nested_and_short_if.py`](06_nested_and_short_if.py) · Run: `python lesson-05-if-else\06_nested_and_short_if.py`

A **nested `if`** is an `if` inside another `if` — indent one more level:

```python
if env == "prod":
    print("Checking production...")
    if cpu > 90:
        print("  Production CPU is critical")
    else:
        print("  Production CPU is fine")
```

💡 Many levels are hard to read. Often `and` is cleaner: `if env == "prod" and cpu > 90:`

The **one-line `if`** (called a *conditional expression*) picks between two values:

```python
status = "FULL" if disk > 80 else "OK"
```

Read it as: *status is "FULL" if disk > 80, otherwise "OK"*. Use it only for **simple** choices.

### 🌍 Where is this used in real projects?
- **Cloud:** `replicas = 3 if env == "prod" else 1`
- **Cloud:** nested checks — first "is this production?", then "which alert level?"
- **GenAI:** `model = "large-model" if long_question else "small-fast-model"` (a smaller model is cheaper and faster for easy questions)

---

## 7. Real-world example: everything together

▶️ Code: [`07_real_world_example.py`](07_real_world_example.py) · Run: `python lesson-05-if-else\07_real_world_example.py`

| Task | Tools used |
|---|---|
| Server health check with 3 levels | `if` / `elif` / `else`, `or` |
| Settings for each environment, with validation | `not in`, `strip()`, `lower()` |
| Budget alert at 80% and 100% | comparisons, `elif`, `:.0%` |
| Check an AI answer before showing it (empty? sensitive? too long?) | `not`, `in`, `or`, `len()`, slicing |
| Pick a cheaper AI model for short questions | one-line `if` |

Output:
```
[CRITICAL] web-1: CPU 88.5%, Memory 91.0%, Disk 45.0%
prod: 3 replicas, log level WARNING
Budget warning: 91% used
Answer: Restart the service and check the database connection.
Using large-model for: Summarize this 40-page architecture document
```

---

## ⚠️ Common mistakes

### 1. `=` instead of `==`
```python
❌ if cpu = 95:
```
```
SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?
```
```python
✅ if cpu == 95:
```

### 2. Missing colon
```python
❌ if cpu > 90
    print("High")
```
```
SyntaxError: expected ':'
```
```python
✅ if cpu > 90:
```

### 3. Missing indentation
```python
❌ if cpu > 90:
print("High")
```
```
IndentationError: expected an indented block after 'if' statement on line 2
```
```python
✅ if cpu > 90:
    print("High")
```

### 4. Uneven indentation
```python
❌ if cpu > 90:
    print("a")
  print("b")
```
```
IndentationError: unindent does not match any outer indentation level
```
✅ Use exactly 4 spaces for every level. In VS Code, press **Tab** and it adds 4 spaces for you.

### 5. `else if` instead of `elif`
```python
❌ else if cpu > 50:
```
```
SyntaxError: expected ':'
```
```python
✅ elif cpu > 50:
```

### 6. Comparing text with a number
```python
❌ replicas = "5"
if replicas > 3:
```
```
TypeError: '>' not supported between instances of 'str' and 'int'
```
```python
✅ if int(replicas) > 3:
```

### 7. The `or` trap 🔴 (no error, always True!)
```python
❌ env = "qa"
if env == "dev" or "prod":
    print("matched!")     # prints "matched!" even for "qa"
```
```python
✅ if env == "dev" or env == "prod":
✅ if env in ("dev", "prod"):        # even better
```
Python reads it as `(env == "dev") or ("prod")`. A non-empty string like `"prod"` is truthy, so the whole condition is always `True`.

### 8. Wrong `elif` order 🔴 (no error, wrong answer!)
```python
❌ if cpu > 50:
    status = "NORMAL"
elif cpu > 90:
    status = "CRITICAL"     # never reached: 95 already matched "> 50"
```
```python
✅ if cpu > 90:
    status = "CRITICAL"
elif cpu > 50:
    status = "NORMAL"
```

---

## Quick recap

| Concept | Example |
|---|---|
| Compare | `>`, `<`, `>=`, `<=`, `==`, `!=` |
| Range check | `50 <= cpu <= 90` |
| if / else | `if cpu > 90:` … `else:` … |
| More choices | `elif cpu > 75:` |
| Combine | `and`, `or`, `not` |
| Allowed value? | `if env in VALID_ENVS:` |
| Empty? | `if not answer:` |
| No value? | `if api_key is None:` |
| One-line if | `"FULL" if disk > 80 else "OK"` |

---

## 🏋️ Exercises

Create each file inside the `lesson-05-if-else` folder and run it. Try first, then check the solution.

### Exercise 1 — Even or odd 🟢 Easy
Create `ex1_even_odd.py` with `number = 7`. Print whether it's even or odd:
```
7 is odd
```
💡 Hint: use `%` from Lesson 02.

✅ Solution: [`solutions/ex1_even_odd.py`](solutions/ex1_even_odd.py)

### Exercise 2 — Grade calculator 🟢 Easy
Create `ex2_grade.py` with `score = 82`. Grades: 90+ → A, 80+ → B, 70+ → C, 60+ → D, else F. Score 60 or more is a PASS (use a one-line `if`). Print:
```
Score: 82 | Grade: B | Result: PASS
```
✅ Solution: [`solutions/ex2_grade.py`](solutions/ex2_grade.py)

### Exercise 3 — Server resource alert 🟡 Medium
Create `ex3_resource_alert.py` with `server = "db-1"`, `cpu = 87.5`, `disk = 92.0`.
For both CPU and disk: above 90 → `CRITICAL`, above 75 → `WARNING`, else `OK`. Then decide the action: any CRITICAL → page the on-call engineer; any WARNING → create a ticket; else none. Print:
```
db-1 CPU  : 87.5% -> WARNING
db-1 Disk : 92.0% -> CRITICAL
Action: page the on-call engineer
```
✅ Solution: [`solutions/ex3_resource_alert.py`](solutions/ex3_resource_alert.py)

### Exercise 4 — Environment config 🟡 Medium
Create `ex4_env_config.py` with `VALID_ENVS = ("dev", "staging", "prod")` and `env_input = "  Staging "`.
Clean the input. If it's not valid, print an error. Otherwise set: prod → 3 replicas, large; staging → 2, medium; dev → 1, small. Debug mode is `on` only for dev. Print:
```
Environment : staging
Replicas    : 2
Server size : medium
Debug mode  : off
```
Then change `env_input` to `"qa"` and check that you get:
```
Error: 'qa' is not valid. Use: dev, staging, prod
```
✅ Solution: [`solutions/ex4_env_config.py`](solutions/ex4_env_config.py)

### Exercise 5 — AI response checker 🔴 Hard
Create `ex5_ai_response_check.py` with:
```python
MAX_LENGTH = 60
ai_answer = "\n  The deployment failed because the container ran out of memory.  "
confidence_text = "8"
```
1. Clean the answer. If it's empty → `EMPTY`. If it contains "password" or "api key" (any case) → `BLOCKED`. If it's longer than `MAX_LENGTH` → show only the first 60 characters + `...`. Else show it all.
2. `confidence_text` arrives as text. If it's a whole number: 7+ → HIGH, 4+ → MEDIUM, else LOW. If not, print that it's invalid.

Print:
```
Status: OK (shortened)
Answer: The deployment failed because the container ran out of memor...
Confidence: 8/10 (HIGH)
```
✅ Solution: [`solutions/ex5_ai_response_check.py`](solutions/ex5_ai_response_check.py)

---

➡️ **Next:** Lesson 06 — Loops: repeating work for every item in a list
