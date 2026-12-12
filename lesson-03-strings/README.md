# Lesson 03 — Strings: Working with Text

🌐 **English** | [हिंदी](README.hi.md)

🎯 **Interview prep:** [Interview questions & answers](interview-questions.md) for this lesson

Almost everything you handle in cloud and AI work is text: file names, server IDs, log lines, and every prompt and answer from an AI model. This lesson teaches you how to cut, clean, search and combine text.

Each topic has its own file. Run them one by one, in order:

| # | Topic | File |
|---|---|---|
| 1 | Creating strings | [`01_creating_strings.py`](01_creating_strings.py) |
| 2 | Indexing & slicing | [`02_indexing_slicing.py`](02_indexing_slicing.py) |
| 3 | Changing text (methods) | [`03_changing_text.py`](03_changing_text.py) |
| 4 | Searching text | [`04_searching_text.py`](04_searching_text.py) |
| 5 | split & join | [`05_split_join.py`](05_split_join.py) |
| 6 | Real-world example | [`06_real_world_example.py`](06_real_world_example.py) |

```powershell
python lesson-03-strings\01_creating_strings.py
```
After running each file, read its section below and match the output with the code.

---

## 1. Creating strings

▶️ Code: [`01_creating_strings.py`](01_creating_strings.py) · Run: `python lesson-03-strings\01_creating_strings.py`

A **string** is text inside quotes. Single `'...'` and double `"..."` quotes work the same:

```python
city = "Paris"
country = 'France'
```

Use one type of quote outside when the text has the other type inside:

```python
message = "It's working"
```

**Triple quotes** create text that spans many lines:

```python
note = """Line one
Line two
Line three"""
```

**Escape characters** start with a backslash `\` and have a special meaning:

| Write | Meaning | Example | Output |
|---|---|---|---|
| `\n` | New line | `"First\nSecond"` | First *(new line)* Second |
| `\t` | Tab (a big space) | `"Name:\tAlex"` | `Name:	Alex` |
| `\"` | A double quote | `"He said \"Hi\""` | `He said "Hi"` |
| `\\` | One backslash | `"C:\\Users"` | `C:\Users` |

**Raw strings:** put `r` before the quotes and backslashes are kept as they are. Very useful for Windows paths:

```python
print(r"C:\new\test")    # C:\new\test
```

`len()` counts the characters. Spaces count too:

```python
len("Hello World")    # 11
```

### 🌍 Where is this used in real projects?
- **Cloud:** file paths, server names, region names, error messages — all strings
- **GenAI:** a long prompt is usually written with **triple quotes**, so it's easy to read:
  ```python
  prompt = """You are a helpful cloud expert.
  Answer in 3 short bullet points.
  Question: Why is my server slow?"""
  ```
- **GenAI:** `len()` gives a quick idea of how long a text is before you send it to an AI model (AI models have a size limit)

---

## 2. Indexing & slicing

▶️ Code: [`02_indexing_slicing.py`](02_indexing_slicing.py) · Run: `python lesson-03-strings\02_indexing_slicing.py`

Every character in a string has a position number called an **index**. Counting starts at **0**, not 1:

```
 P   Y   T   H   O   N
 0   1   2   3   4   5     ← index
-6  -5  -4  -3  -2  -1     ← negative index (counts from the end)
```

**Indexing** gets **one** character:

```python
word = "PYTHON"
word[0]     # 'P'  (first)
word[-1]    # 'N'  (last)
```

**Slicing** gets a **part** of the text with `text[start:end]`. The `start` is included, the `end` is **not**:

| Code | Result | Meaning |
|---|---|---|
| `word[0:2]` | `PY` | positions 0 and 1 |
| `word[2:5]` | `THO` | positions 2, 3, 4 |
| `word[:3]` | `PYT` | from the beginning to position 2 |
| `word[3:]` | `HON` | from position 3 to the end |
| `word[-3:]` | `HON` | the last 3 characters |
| `word[::2]` | `PTO` | every 2nd character |
| `word[::-1]` | `NOHTYP` | reversed |

💡 Easy way to remember: `text[:3]` = **first 3** characters, `text[-3:]` = **last 3** characters.

### 🌍 Where is this used in real projects?
- **Cloud:** get the year, month and day from a date in a log:
  ```python
  date = "2026-12-12"
  date[:4]     # '2026'
  ```
- **Cloud (security):** show only the last 4 digits of an account number: `account[-4:]`
- **GenAI:** show a short preview of a long AI answer: `answer[:100] + "..."`
- **GenAI:** cut a big document into pieces (chunks) to send to an AI model: `text[0:1000]`, `text[1000:2000]`...

---

## 3. Changing text (string methods)

▶️ Code: [`03_changing_text.py`](03_changing_text.py) · Run: `python lesson-03-strings\03_changing_text.py`

A **method** is a function that belongs to a value. You call it with a dot and brackets: `text.upper()`.

| Method | What it does | Example → Result |
|---|---|---|
| `upper()` | ALL CAPITALS | `"alex".upper()` → `ALEX` |
| `lower()` | all small letters | `"ALEX".lower()` → `alex` |
| `title()` | First Letter Of Each Word | `"alex johnson".title()` → `Alex Johnson` |
| `capitalize()` | Only the first letter | `"alex johnson".capitalize()` → `Alex johnson` |
| `strip()` | Removes spaces from both ends | `"  hi  ".strip()` → `hi` |
| `lstrip()` / `rstrip()` | Removes spaces from the left / right only | `"  hi  ".lstrip()` → `hi  ` |
| `replace(old, new)` | Swaps every match | `"a b c".replace(" ", "-")` → `a-b-c` |

**Strings are immutable** — they can't be changed. A method gives you a **new** string, and the original stays the same:

```python
env = "PROD"
env.lower()
print(env)          # PROD  (unchanged!)

env = env.lower()   # store the result to keep it
print(env)          # prod
```

**Chaining:** you can use several methods in a row. They run left to right:

```python
"  My App  ".strip().lower().replace(" ", "-")    # 'my-app'
```

### 🌍 Where is this used in real projects?
- **Cloud:** resource names often must be lowercase with no spaces. Turn user text into a valid name:
  ```python
  "  Payments API  ".strip().lower().replace(" ", "-")    # 'payments-api'
  ```
- **Cloud:** settings may arrive as `"PROD"`, `"Prod"` or `"prod"`. Use `.lower()` so they all match.
- **GenAI:** AI answers often have extra spaces or new lines at the start or end. Always clean them with `.strip()` before using them.
- **GenAI:** fill a prompt template: `template.replace("{QUESTION}", user_question)`

---

## 4. Searching text

▶️ Code: [`04_searching_text.py`](04_searching_text.py) · Run: `python lesson-03-strings\04_searching_text.py`

| Tool | What it gives you | Example → Result |
|---|---|---|
| `in` | `True` / `False`: is it inside? | `"timeout" in log` → `True` |
| `startswith()` | `True` / `False` | `log.startswith("ERROR")` → `True` |
| `endswith()` | `True` / `False` | `"report.pdf".endswith(".pdf")` → `True` |
| `find()` | Position of the first match, or `-1` if not found | `log.find("database")` → `7` |
| `count()` | How many times it appears | `"banana".count("a")` → `3` |
| `isdigit()` | Only digits? | `"12345".isdigit()` → `True` · `"12.5".isdigit()` → `False` |
| `isalpha()` | Only letters? | `"Alex".isalpha()` → `True` |
| `isspace()` | Only spaces? | `"   ".isspace()` → `True` |

⚠️ Searching is **case-sensitive**: `"error" in "ERROR: ..."` is `False`. Convert to lowercase first:

```python
"error" in log.lower()    # True
```

### 🌍 Where is this used in real projects?
- **Cloud:** find problem lines in logs: `"ERROR" in line`, `"timeout" in line.lower()`
- **Cloud:** check file types before uploading: `file_name.endswith(".csv")`
- **Cloud:** check that a value is a number before converting: `"8080".isdigit()`
- **GenAI:** check if the AI's answer contains a word you need: `"yes" in answer.lower()`
- **GenAI (safety):** check if a user's message contains words you don't allow before sending it to the AI

---

## 5. split & join

▶️ Code: [`05_split_join.py`](05_split_join.py) · Run: `python lesson-03-strings\05_split_join.py`

**`split()`** breaks text into pieces. It gives you a **list** of strings (lists are covered in Lesson 04 — for now, use `[0]`, `[1]`... to get a piece, just like indexing):

```python
words = "Python is easy to learn".split()    # split on spaces
# ['Python', 'is', 'easy', 'to', 'learn']
words[0]      # 'Python'
len(words)    # 5
```

Split on any separator:

```python
parts = "alex,25,paris".split(",")    # ['alex', '25', 'paris']
parts[2]                              # 'paris'
```

**maxsplit:** split only the first N times:

```python
"2026-12-12 ERROR Disk is almost full".split(" ", 2)
# ['2026-12-12', 'ERROR', 'Disk is almost full']
```

**`join()`** is the opposite — it glues pieces together. Write the **separator first**:

```python
"-".join(["prod", "payments", "bucket"])    # 'prod-payments-bucket'
```

### 🌍 Where is this used in real projects?
- **Cloud:** read parts of a cloud ID (an AWS **ARN**):
  ```python
  arn = "arn:aws:ec2:ap-south-1:123456789012:instance/i-0abc123def"
  arn.split(":")[3]    # 'ap-south-1'  (the region)
  ```
- **Cloud:** read a line from a CSV file: `line.split(",")`
- **Cloud:** build names from parts: `"-".join([env, app, "logs"])`
- **GenAI:** count words in an AI answer: `len(answer.split())`
- **GenAI:** join many small text pieces into one prompt: `"\n".join(pieces)`

---

## 6. Real-world example: everything together

▶️ Code: [`06_real_world_example.py`](06_real_world_example.py) · Run: `python lesson-03-strings\06_real_world_example.py`

This script does 5 real tasks with only the tools from this lesson:

| Task | Tools used |
|---|---|
| Read service, region and instance ID from an AWS ARN | `split(":")`, indexing |
| Read the date, level and message from a log line | `split(" ", 4)`, `in`, `lower()` |
| Build a valid bucket name from messy user text | `strip()`, `lower()`, `replace()`, f-string |
| Clean an AI answer and check it | `strip()`, `in`, `split()`, `len()` |
| Show a short preview of a long text | slicing `[:40]` |

One new trick in this file: `split()` can fill **several variables at once**. The number of variables must match the number of pieces:

```python
log_date, log_time, level, app, message = log_line.split(" ", 4)
```

Output:
```
Service: ec2 | Region: ap-south-1 | Instance: i-0abc123def
[ERROR] payments-api at 10:15:32: Timeout connecting to database
Needs attention: True
Bucket name: prod-payments-api-logs
AI answer: The error is caused by a database TIMEOUT. Restart the connection pool.
Mentions timeout: True
Word count: 12
Preview: Python is a popular language for buildin...
```

---

## ⚠️ Common mistakes

### 1. Index out of range
```python
❌ word = "PYTHON"
print(word[10])
```
```
IndexError: string index out of range
```
```python
✅ print(word[-1])     # last character, works for any length
```
`"PYTHON"` has 6 characters, so the last index is `5`, not `6`.

### 2. Trying to change one character
```python
❌ word = "PYTHON"
word[0] = "J"
```
```
TypeError: 'str' object does not support item assignment
```
```python
✅ word = "J" + word[1:]     # JYTHON
```
Strings are immutable. Build a new string instead.

### 3. Forgetting to store the result 🔴 (no error!)
```python
❌ env = "PROD"
env.lower()
print(env)      # PROD
```
```python
✅ env = env.lower()
print(env)      # prod
```
Methods return a **new** string. If you don't store it, the change is lost.

### 4. Forgetting the brackets `()`
```python
❌ print(name.upper)
```
```
<built-in method upper of str object at 0x7f1eb1397360>
```
```python
✅ print(name.upper())
```
Without `()` the method is not run — Python just describes it.

### 5. Case-sensitive search 🔴 (no error!)
```python
❌ "error" in "ERROR: disk full"      # False
```
```python
✅ "error" in "ERROR: disk full".lower()      # True
```

### 6. Backslashes in Windows paths 🔴 (no error!)
```python
❌ print("C:\new\test")
```
```
C:
ew	est
```
```python
✅ print(r"C:\new\test")      # C:\new\test
```
`\n` became a new line and `\t` became a tab. Use a raw string (`r"..."`) or `\\`.

### 7. Adding text to the result of split()
```python
❌ parts = "a,b".split(",")
print(parts + "c")
```
```
TypeError: can only concatenate list (not "str") to list
```
```python
✅ print(parts[0] + "c")      # ac
```
`split()` gives a **list**, not a string. Pick a piece first.

---

## Quick recap

| Concept | Example |
|---|---|
| Create a string | `"Paris"`, `'Paris'`, `"""many lines"""` |
| New line / tab | `"\n"`, `"\t"` |
| Raw string | `r"C:\new"` |
| Length | `len(text)` |
| One character | `text[0]`, `text[-1]` |
| Part of the text | `text[2:5]`, `text[:3]`, `text[-3:]` |
| Reverse | `text[::-1]` |
| Change case | `upper()`, `lower()`, `title()` |
| Clean spaces | `strip()` |
| Replace | `replace(" ", "-")` |
| Search | `in`, `find()`, `startswith()`, `endswith()`, `count()` |
| Split / join | `text.split(",")`, `"-".join(pieces)` |

---

## 🏋️ Exercises

Create each file inside the `lesson-03-strings` folder and run it. Try first, then check the solution.

### Exercise 1 — Name formatter 🟢 Easy
Create `ex1_name_formatter.py` with `full_name = "   alex   johnson  "` (notice the extra spaces).
Clean it, make it title case, and get the initials. Print:
```
Name: Alex Johnson | Initials: AJ | Length: 12
```
💡 Hint: `split()` without arguments also removes extra spaces in the middle.

✅ Solution: [`solutions/ex1_name_formatter.py`](solutions/ex1_name_formatter.py)

### Exercise 2 — Email parts 🟢 Easy
Create `ex2_email_parts.py` with `email = "Alex.Johnson@Example.com"`. Make it lowercase, then split it at `@`. Print:
```
Username: alex.johnson
Domain: example.com
Is .com: True
```
✅ Solution: [`solutions/ex2_email_parts.py`](solutions/ex2_email_parts.py)

### Exercise 3 — Cloud resource name 🟡 Medium
Create `ex3_resource_name.py` with `app_name = "  Payments API  "` and `env = "PROD"`.
Build a bucket name in the format `env-app-bucket` (all lowercase, spaces replaced with `-`). Print:
```
Bucket name: prod-payments-api-bucket
Length: 24
Is production: True
```
✅ Solution: [`solutions/ex3_resource_name.py`](solutions/ex3_resource_name.py)

### Exercise 4 — Log line parser 🟡 Medium
Create `ex4_log_parser.py` with:
```python
log_line = "2026-12-12 14:02:11 WARNING auth-service Too many login attempts"
```
Split it into date, time, level, service and message (the message has spaces too!). Print:
```
Date    : 2026-12-12
Time    : 14:02:11
Level   : WARNING
Service : auth-service
Message : Too many login attempts
Year    : 2026
```
✅ Solution: [`solutions/ex4_log_parser.py`](solutions/ex4_log_parser.py)

### Exercise 5 — Cloud ARN parser with a hidden account ID 🔴 Hard
Create `ex5_arn_parser.py` with:
```python
arn = "arn:aws:ec2:ap-south-1:123456789012:instance/i-0abc123def"
```
Get the service, region, account ID and resource. **Hide** the account ID except the last 4 digits (use `*` repetition and slicing). Print:
```
Service  : EC2
Region   : ap-south-1
Account  : ********9012
Resource : instance -> i-0abc123def
```
✅ Solution: [`solutions/ex5_arn_parser.py`](solutions/ex5_arn_parser.py)
