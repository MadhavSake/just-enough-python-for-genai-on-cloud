# Lesson 06 — Loops: Repeating Work

🌐 **English** | [हिंदी](README.hi.md)

🎯 **Interview prep:** [Interview questions & answers](interview-questions.md) for this lesson

You have a list of 500 servers. Checking each one with its own `if` would take 500 blocks of code. A **loop** lets you write the work **once** and repeat it for every item. Together with `if` (Lesson 05), loops are what turn a few lines of Python into real automation.

Each topic has its own file. Run them one by one, in order:

| # | Topic | File |
|---|---|---|
| 1 | The `for` loop | [`01_for_loop.py`](01_for_loop.py) |
| 2 | `range()` — repeat a number of times | [`02_range.py`](02_range.py) |
| 3 | Loops + `if`: filter, count, total, build | [`03_loop_with_if.py`](03_loop_with_if.py) |
| 4 | `break` and `continue` | [`04_break_continue.py`](04_break_continue.py) |
| 5 | The `while` loop | [`05_while_loop.py`](05_while_loop.py) |
| 6 | `enumerate`, `zip`, list comprehensions, nested loops | [`06_loop_tools.py`](06_loop_tools.py) |
| 7 | Real-world example | [`07_real_world_example.py`](07_real_world_example.py) |

```powershell
python lesson-06-loops\01_for_loop.py
```
After running each file, read its section below and match the output with the code.

---

## 1. The `for` loop

▶️ Code: [`01_for_loop.py`](01_for_loop.py) · Run: `python lesson-06-loops\01_for_loop.py`

A `for` loop repeats the indented lines **once for each item** in a list:

```python
servers = ["web-1", "web-2", "db-1"]

for server in servers:
    print(f"Checking {server}...")

print("All servers checked.")     # not indented → runs once, after the loop
```

**How it works:**

| Round | `server` is | Prints |
|---|---|---|
| 1 | `"web-1"` | `Checking web-1...` |
| 2 | `"web-2"` | `Checking web-2...` |
| 3 | `"db-1"` | `Checking db-1...` |
| — | no more items | the loop ends |

Same rules as `if`: the line ends with a **colon** `:` and the body is **indented**.

`for` works on tuples and strings too: `for env in ("dev", "prod"):`, `for letter in "AWS":`.

💡 Name the loop variable as the **singular** of the list: `for server in servers`, `for cost in costs`, `for message in messages`.

### 🌍 Where is this used in real projects?
- **Cloud:** check, restart, tag or back up **every** server in a list
- **Cloud:** deploy the same app to every environment: `for env in ("dev", "staging", "prod"):`
- **GenAI:** send every question in a list to the AI model, one by one

---

## 2. `range()` — repeat a number of times

▶️ Code: [`02_range.py`](02_range.py) · Run: `python lesson-06-loops\02_range.py`

`range()` gives you a sequence of numbers to loop over:

| Code | Numbers | Notes |
|---|---|---|
| `range(5)` | 0, 1, 2, 3, 4 | starts at 0, **end not included** |
| `range(1, 4)` | 1, 2, 3 | `range(start, stop)` |
| `range(0, 20, 5)` | 0, 5, 10, 15 | `range(start, stop, step)` |
| `range(3, 0, -1)` | 3, 2, 1 | counting down |

```python
for i in range(1, 4):
    print("Attempt", i)
```

To see the numbers, turn it into a list: `list(range(1, 11))` → `[1, 2, ..., 10]`.

💡 Just like slicing, the **end is not included**. To get 1 to 10, write `range(1, 11)`.

### 🌍 Where is this used in real projects?
- **Cloud:** create 5 servers named `web-1` … `web-5`: `for i in range(1, 6):`
- **Cloud:** retry a failed connection up to 3 times: `for attempt in range(1, 4):`
- **GenAI:** split a long document into chunks — `range(0, len(text), 1000)` gives the start position of each chunk (see Section 7)

---

## 3. Loops + `if`: filter, count, total, build

▶️ Code: [`03_loop_with_if.py`](03_loop_with_if.py) · Run: `python lesson-06-loops\03_loop_with_if.py`

Almost every real loop does one of these four jobs:

**Filter** — act only on some items:
```python
for cpu in cpu_values:
    if cpu > 90:
        print(f"High CPU: {cpu}%")
```

**Count** — start a counter at `0` **before** the loop:
```python
high_count = 0
for cpu in cpu_values:
    if cpu > 90:
        high_count += 1          # same as: high_count = high_count + 1
```

**Total** — add up values:
```python
total = 0
for cost in costs:
    total += cost
```

**Build a new list** — start with an empty list and `append`:
```python
healthy = []
for cpu in cpu_values:
    if cpu <= 90:
        healthy.append(cpu)
```

**Convert a whole list** (promised in Lesson 04!):
```python
ports = []
for p in "22,80,443".split(","):
    ports.append(int(p))         # [22, 80, 443]
```

💡 `+=` is a shortcut: `x += 1` means `x = x + 1`. There's also `-=`, `*=` and `/=`.

### 🌍 Where is this used in real projects?
- **Cloud:** list only the servers above 90% CPU; count how many failed; add up the cost of all resources
- **Cloud:** read numbers from a file (they arrive as text) and convert them all
- **GenAI:** count how many AI answers were empty; add up the tokens used by all requests to estimate the bill

---

## 4. `break` and `continue`

▶️ Code: [`04_break_continue.py`](04_break_continue.py) · Run: `python lesson-06-loops\04_break_continue.py`

| Keyword | What it does |
|---|---|
| `break` | **Stops the whole loop** right away |
| `continue` | **Skips the rest of this round** and goes to the next item |

```python
for server in servers:
    if server == "db-1":
        print("Found the database server!")
        break                    # no need to check the rest

for value in values:
    if not value.isdigit():
        continue                 # skip bad values
    total += int(value)
```

**`for` … `else`:** the `else` block runs only if the loop finished **without** `break`. Handy for "not found" messages:

```python
for server in servers:
    if server == "queue-1":
        break
else:
    print("queue-1 was not found in the list")
```

### 🌍 Where is this used in real projects?
- **Cloud:** `break` — stop searching once you find the server you need; stop deploying if one step fails
- **Cloud:** `continue` — skip empty lines or comment lines when reading a config file
- **GenAI:** `continue` — skip documents that are empty or too short before sending them to the AI

---

## 5. The `while` loop

▶️ Code: [`05_while_loop.py`](05_while_loop.py) · Run: `python lesson-06-loops\05_while_loop.py`

`while` repeats **as long as** a condition is `True`. Use it when you **don't know** in advance how many rounds you'll need:

```python
count = 3
while count > 0:
    print("Countdown:", count)
    count -= 1        # IMPORTANT: change the variable, or the loop never ends!
```

**The retry pattern** — very common in cloud code:

```python
MAX_RETRIES = 3
attempt = 1
while attempt <= MAX_RETRIES:
    # try to connect...
    if result == "success":
        break
    attempt += 1
else:
    print("All retries failed")
```

| | `for` | `while` |
|---|---|---|
| Use when | you have a list or know the count | you repeat **until** something happens |
| Example | every server in a list | retry until it connects |

⚠️ If the condition never becomes `False`, the loop runs **forever**. Press **Ctrl + C** in the terminal to stop it.

### 🌍 Where is this used in real projects?
- **Cloud:** retry a network call that sometimes fails; wait until a new server's status becomes "running"
- **GenAI:** keep asking the AI until it returns a valid answer (with a maximum number of tries, so it can't loop forever and run up your bill)

---

## 6. `enumerate`, `zip`, list comprehensions, nested loops

▶️ Code: [`06_loop_tools.py`](06_loop_tools.py) · Run: `python lesson-06-loops\06_loop_tools.py`

**`enumerate`** gives you the position **and** the item:
```python
for i, server in enumerate(servers, start=1):
    print(f"{i}. {server}")       # 1. web-1  2. web-2 ...
```

**`zip`** loops over two lists side by side:
```python
for server, cpu in zip(servers, cpu_values):
    print(f"{server}: {cpu}%")
```

**List comprehension** builds a list in **one line**:
```python
upper_names = [s.upper() for s in servers]           # change every item
high = [cpu for cpu in cpu_values if cpu > 50]       # keep only some items
ports = [int(p) for p in "22,80,443".split(",")]     # convert every item
```
Read it as: *"give me `s.upper()` for each `s` in `servers`"*. It does the same as a loop with `append`, just shorter. Use it for **simple** cases.

**Nested loops** — a loop inside a loop:
```python
for env in ["dev", "prod"]:
    for app in ["api", "web"]:
        print(f"{env}-{app}")     # dev-api, dev-web, prod-api, prod-web
```

### 🌍 Where is this used in real projects?
- **Cloud:** `zip` server names with their CPU values; `enumerate` to number lines in a report
- **Cloud:** nested loops to create every combination, e.g. every app in every region
- **GenAI:** clean a list of texts in one line before sending them to an AI: `[t.strip() for t in texts if t.strip()]`

---

## 7. Real-world example: everything together

▶️ Code: [`07_real_world_example.py`](07_real_world_example.py) · Run: `python lesson-06-loops\07_real_world_example.py`

| Task | Tools used |
|---|---|
| Health check for every server, collect the critical ones | `for`, `zip`, one-line `if`, `append` |
| Read log lines and count errors and warnings | `for`, `split`, `if`/`elif`, counters |
| Split a document into chunks for RAG | `range(0, len, step)`, slicing |
| Find which chunks mention a word | list comprehension, `enumerate`, `in` |
| Send requests to an API in batches of 2 | `range` with a step, slicing |

Output:
```
web-1     45.0%  OK
web-2     93.5%  CRITICAL
db-1      78.0%  OK
cache-1   97.2%  CRITICAL
Critical servers (2): web-2, cache-1

  -> 2026-12-12 10:00:05 ERROR database timeout
  -> 2026-12-12 10:00:12 ERROR disk full
Errors: 2 | Warnings: 1 | Total lines: 5

Chunk 1: 'Python is simple. Cloud platforms run ap'
Chunk 2: 'ps. AI models answer questions using you'
Chunk 3: 'r own documents.'

Chunks that mention 'ai': [2]
Sending batch: ['Q1', 'Q2']
Sending batch: ['Q3', 'Q4']
Sending batch: ['Q5']
```

💡 Notice the chunks cut words in half (`ap` / `ps`). Real AI apps usually split on sentences or words, and let chunks **overlap** a little so no meaning is lost — you'll build an overlapping chunker in Exercise 5.

💡 `{server:<8}` and `{cpu:>5}` in the f-string pad the text to a fixed width (`<` left-aligned, `>` right-aligned), so the columns line up.

---

## ⚠️ Common mistakes

### 1. Missing colon
```python
❌ for s in servers
    print(s)
```
```
SyntaxError: expected ':'
```
```python
✅ for s in servers:
```

### 2. Missing indentation
```python
❌ for s in servers:
print(s)
```
```
IndentationError: expected an indented block after 'for' statement on line 2
```
```python
✅ for s in servers:
    print(s)
```

### 3. Looping over a number instead of a list
```python
❌ for i in len(servers):
```
```
TypeError: 'int' object is not iterable
```
```python
✅ for i in range(len(servers)):
✅ for server in servers:            # usually what you really want
```

### 4. A decimal number in `range()`
```python
❌ for i in range(5.0):
```
```
TypeError: 'float' object cannot be interpreted as an integer
```
```python
✅ for i in range(5):
```

### 5. Off by one 🔴 (no error, one item missing!)
```python
❌ for i in range(1, 10):     # 1 to 9 — 10 is missing!
```
```python
✅ for i in range(1, 11):     # 1 to 10
```

### 6. `print` inside the loop instead of after it 🔴 (no error, wrong output!)
```python
❌ total = 0
for c in [1, 2, 3]:
    total += c
    print("Total:", total)    # prints 3 times: 1, 3, 6
```
```python
✅ for c in [1, 2, 3]:
    total += c
print("Total:", total)        # prints once: 6
```
The indentation decides whether a line runs **every round** or **once after** the loop.

### 7. Removing items from the list you're looping over 🔴 (no error, items skipped!)
```python
❌ nums = [1, 2, 2, 3]
for n in nums:
    if n == 2:
        nums.remove(n)
print(nums)     # [1, 2, 3] — one 2 was skipped!
```
```python
✅ nums = [n for n in nums if n != 2]     # [1, 3]
```
Changing a list while looping over it makes Python skip items. Build a **new** list instead.

### 8. A `while` loop that never ends 🔴 (no error, runs forever!)
```python
❌ count = 3
while count > 0:
    print(count)          # count never changes → runs forever
```
```python
✅ while count > 0:
    print(count)
    count -= 1
```
If it happens, press **Ctrl + C** to stop the program.

---

## Quick recap

| Concept | Example |
|---|---|
| Loop over a list | `for server in servers:` |
| Repeat N times | `for i in range(5):` |
| Range with start / step | `range(1, 11)`, `range(0, 20, 5)` |
| Counter | `count = 0` … `count += 1` |
| Total | `total = 0` … `total += cost` |
| Build a list | `result = []` … `result.append(x)` |
| Stop the loop | `break` |
| Skip this round | `continue` |
| Repeat until | `while condition:` |
| Position + item | `for i, x in enumerate(items, start=1):` |
| Two lists together | `for a, b in zip(list1, list2):` |
| One-line list | `[x.upper() for x in items if x]` |

---

## 🏋️ Exercises

Create each file inside the `lesson-06-loops` folder and run it. Try first, then check the solution.

### Exercise 1 — Multiplication table 🟢 Easy
Create `ex1_multiplication_table.py` with `number = 7`. Print its table from 1 to 10:
```
7 x  1 =  7
7 x  2 = 14
...
7 x 10 = 70
```
💡 Hint: `{i:>2}` pads a number to 2 characters so the columns line up.

✅ Solution: [`solutions/ex1_multiplication_table.py`](solutions/ex1_multiplication_table.py)

### Exercise 2 — Even and odd statistics 🟢 Easy
Create `ex2_even_odd_stats.py` with `numbers = [12, 7, 3, 18, 25, 40, 9]`. Using one loop, collect the even numbers, add them up, and count the odd ones. Print:
```
Even numbers : [12, 18, 40]
Sum of evens : 70
Odd count    : 4
```
✅ Solution: [`solutions/ex2_even_odd_stats.py`](solutions/ex2_even_odd_stats.py)

### Exercise 3 — Clean and total cost values 🟡 Medium
Create `ex3_clean_costs.py` with:
```python
costs_text = ["120.5", "80", "N/A", "45.25", "", "300"]
```
Skip the invalid values with `continue`, convert the valid ones to `float`, and add them up. Print:
```
Skipping invalid value: 'N/A'
Skipping invalid value: ''
Valid costs : [120.5, 80.0, 45.25, 300.0]
Total       : $545.75
Skipped     : 2
```
💡 Hint: `"45.25".isdigit()` is `False` because of the dot. Try `value.replace(".", "", 1).isdigit()` — it removes **one** dot before checking.

✅ Solution: [`solutions/ex3_clean_costs.py`](solutions/ex3_clean_costs.py)

### Exercise 4 — Server health report 🟡 Medium
Create `ex4_server_health.py` with:
```python
servers = ["web-1", "web-2", "db-1", "cache-1", "queue-1"]
cpu_values = [55, 91, 82, 30, 96]
```
Above 90 → `CRITICAL`, above 75 → `WARNING`, else `OK`. Number each line, count the critical servers, and remember the **first** critical one. Print:
```
1. web-1     55%  OK
2. web-2     91%  CRITICAL
3. db-1      82%  WARNING
4. cache-1   30%  OK
5. queue-1   96%  CRITICAL
Critical servers: 2
First critical  : web-2
```
💡 Hint: you can combine both tools: `for i, (server, cpu) in enumerate(zip(servers, cpu_values), start=1):`. Start with `first_critical = None` and set it only if it's still `None`.

✅ Solution: [`solutions/ex4_server_health.py`](solutions/ex4_server_health.py)

### Exercise 5 — Document chunker with overlap (RAG) 🔴 Hard
Create `ex5_rag_chunker.py` with:
```python
document = ("Kubernetes runs containers. Containers package apps. "
            "Python apps often call AI models. AI models need clean data.")
CHUNK_SIZE = 30
OVERLAP = 10
```
Split the document into chunks of 30 characters where each chunk **repeats the last 10 characters** of the previous one (so the next chunk starts 20 characters later). Stop once a chunk reaches the end. Then find which chunks contain the word `"models"`. Print:
```
Document length: 113 characters
Chunks created : 6
1: 'Kubernetes runs containers. Co'
2: 'ainers. Containers package app'
3: 'ackage apps. Python apps often'
4: 'apps often call AI models. AI '
5: 'odels. AI models need clean da'
6: 'd clean data.'
Chunks containing 'models': [4, 5]
```
💡 Hint: `range(0, len(document), CHUNK_SIZE - OVERLAP)` gives the start of each chunk. Use `break` when `start + CHUNK_SIZE >= len(document)`.

✅ Solution: [`solutions/ex5_rag_chunker.py`](solutions/ex5_rag_chunker.py)

---

➡️ **Next:** Lesson 07 — Dictionaries & Sets: storing data with labels
