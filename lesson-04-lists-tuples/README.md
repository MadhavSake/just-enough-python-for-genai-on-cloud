# Lesson 04 — Lists & Tuples: Storing Many Values

🌐 **English** | [हिंदी](README.hi.md)

🎯 **Interview prep:** [Interview questions & answers](interview-questions.md) for this lesson

So far, one variable held one value. In real work you handle **many** values together: a list of servers, a list of monthly costs, a list of chat messages sent to an AI. This lesson teaches you how to store, change and analyse groups of values.

Each topic has its own file. Run them one by one, in order:

| # | Topic | File |
|---|---|---|
| 1 | Creating lists | [`01_creating_lists.py`](01_creating_lists.py) |
| 2 | Indexing, slicing & changing items | [`02_indexing_slicing.py`](02_indexing_slicing.py) |
| 3 | Adding & removing items | [`03_adding_removing.py`](03_adding_removing.py) |
| 4 | Useful list tools | [`04_list_tools.py`](04_list_tools.py) |
| 5 | Copying lists (a common trap) | [`05_copying_lists.py`](05_copying_lists.py) |
| 6 | Tuples | [`06_tuples.py`](06_tuples.py) |
| 7 | Real-world example | [`07_real_world_example.py`](07_real_world_example.py) |

```powershell
python lesson-04-lists-tuples\01_creating_lists.py
```
After running each file, read its section below and match the output with the code.

---

## 1. Creating lists

▶️ Code: [`01_creating_lists.py`](01_creating_lists.py) · Run: `python lesson-04-lists-tuples\01_creating_lists.py`

A **list** stores many values in one variable, **in order**. Use square brackets `[ ]` and separate items with commas:

```python
regions = ["ap-south-1", "us-east-1", "eu-west-1"]
ports = [22, 80, 443]
```

A list can hold different types, but usually you keep one type per list:

```python
mixed = ["web-1", 2, 4.5, True]
```

An **empty list** is useful when you'll add items later:

```python
servers = []
```

`len()` tells you how many items a list has:

```python
len(regions)    # 3
len(servers)    # 0
```

Remember `split()` from Lesson 03? It gives you a list:

```python
"prod,web,api".split(",")    # ['prod', 'web', 'api']
```

### 🌍 Where is this used in real projects?
- **Cloud:** a list of server IDs, regions, open ports, file names in a folder, tags on a resource
- **GenAI:** a list of documents to search, a list of chat messages, a list of "stop words" that tell the AI where to stop writing

---

## 2. Indexing, slicing & changing items

▶️ Code: [`02_indexing_slicing.py`](02_indexing_slicing.py) · Run: `python lesson-04-lists-tuples\02_indexing_slicing.py`

Indexing and slicing work **exactly like strings** (Lesson 03):

```python
servers = ["web-1", "web-2", "db-1", "cache-1", "queue-1"]
servers[0]       # 'web-1'
servers[-1]      # 'queue-1'
servers[1:3]     # ['web-2', 'db-1']
servers[-2:]     # ['cache-1', 'queue-1']
```

**The big difference from strings:** lists are **mutable** — you **can** change them:

```python
servers[0] = "web-1-new"
# ['web-1-new', 'web-2', 'db-1', 'cache-1', 'queue-1']
```

A list can contain other lists (a **nested list**). Use two indexes — first the row, then the item:

```python
matrix = [[1, 2, 3], [4, 5, 6]]
matrix[1]       # [4, 5, 6]
matrix[1][2]    # 6
```

### 🌍 Where is this used in real projects?
- **Cloud:** get the first or last server, the last 3 log lines (`logs[-3:]`), or replace one value after a change
- **GenAI:** send only the most recent messages to the AI: `chat_history[-5:]` (AI models have a size limit, so old messages are often dropped)
- **GenAI:** results from an AI search often come back as nested lists

---

## 3. Adding & removing items

▶️ Code: [`03_adding_removing.py`](03_adding_removing.py) · Run: `python lesson-04-lists-tuples\03_adding_removing.py`

| Method | What it does | Example |
|---|---|---|
| `append(item)` | Adds **one** item at the end | `servers.append("cache-1")` |
| `insert(pos, item)` | Adds at a position | `servers.insert(1, "web-2")` |
| `extend(list)` | Adds **many** items at the end | `servers.extend(["q-1", "q-2"])` |
| `remove(value)` | Removes by **value** (first match) | `servers.remove("web-2")` |
| `pop()` | Removes the **last** item and gives it back | `last = servers.pop()` |
| `pop(pos)` | Removes by **position** and gives it back | `first = servers.pop(0)` |
| `del list[pos]` | Deletes by position (gives nothing back) | `del servers[0]` |
| `clear()` | Removes everything | `servers.clear()` |

💡 These methods **change the list itself**. Unlike string methods, you don't need to store the result.

### 🌍 Where is this used in real projects?
- **Cloud:** `append` a new server to your inventory when it starts, `remove` it when it shuts down
- **Cloud:** a simple task queue — add jobs with `append`, take the next job with `pop(0)`
- **GenAI:** every time the user or the AI says something, `append` it to the chat history

---

## 4. Useful list tools

▶️ Code: [`04_list_tools.py`](04_list_tools.py) · Run: `python lesson-04-lists-tuples\04_list_tools.py`

**Math on number lists:**

| Tool | Example (`costs = [120.5, 80.0, 310.25, 45.0, 80.0]`) | Result |
|---|---|---|
| `len()` | `len(costs)` | `5` |
| `sum()` | `sum(costs)` | `635.75` |
| `min()` / `max()` | `min(costs)`, `max(costs)` | `45.0`, `310.25` |
| Average | `sum(costs) / len(costs)` | `127.15` |

**Searching:**

| Tool | Example | Result |
|---|---|---|
| `in` | `80.0 in costs` | `True` |
| `count()` | `costs.count(80.0)` | `2` |
| `index()` | `costs.index(310.25)` | `2` (position of the first match) |

**Sorting — two ways:**

| Tool | Changes the original? | Gives back |
|---|---|---|
| `sorted(costs)` | ❌ No | a **new** sorted list |
| `costs.sort()` | ✅ Yes | nothing (`None`) |

Add `reverse=True` to sort biggest first: `sorted(costs, reverse=True)`.

**Top 3 biggest values** — sort biggest first, then slice:

```python
sorted(costs, reverse=True)[:3]    # [310.25, 120.5, 80.0]
```

**Lists of strings** sort alphabetically, and `join()` turns them into one string:

```python
", ".join(sorted(["db-1", "api-1", "web-1"]))    # 'api-1, db-1, web-1'
```

### 🌍 Where is this used in real projects?
- **Cloud:** total, average and highest monthly cost; the 3 most expensive servers; check if a port is open: `443 in open_ports`
- **Cloud:** print a clean, sorted list of server names in a report
- **GenAI (RAG):** a search returns a relevance score for each document — keep the best ones: `sorted(scores, reverse=True)[:3]`

---

## 5. Copying lists (a common trap)

▶️ Code: [`05_copying_lists.py`](05_copying_lists.py) · Run: `python lesson-04-lists-tuples\05_copying_lists.py`

`=` does **not** copy a list. Both names point to the **same** list, so changing one changes the other:

```python
original = ["web-1", "web-2"]
same_list = original
same_list.append("web-3")
print(original)    # ['web-1', 'web-2', 'web-3']  ← changed too!
```

To make a real copy, use `.copy()`:

```python
real_copy = original.copy()    # also works: original[:] or list(original)
```

`+` joins lists into a **new** list, and `*` repeats a list:

```python
["web-1", "web-2"] + ["db-1"]    # ['web-1', 'web-2', 'db-1']
[0] * 5                          # [0, 0, 0, 0, 0]
```

### 🌍 Where is this used in real projects?
- **Cloud:** keep a "before" copy of a server list, change the working list, then compare them to see what changed
- **GenAI:** start each user's chat from a copy of a default list of instructions, so one user's messages don't leak into another's

---

## 6. Tuples

▶️ Code: [`06_tuples.py`](06_tuples.py) · Run: `python lesson-04-lists-tuples\06_tuples.py`

A **tuple** is like a list, but it **cannot be changed** (immutable). Use round brackets `( )`:

```python
location = ("ap-south-1", "Mumbai")
location[0]     # 'ap-south-1'
```

| | List | Tuple |
|---|---|---|
| Brackets | `[ ]` | `( )` |
| Can change? | ✅ Yes | ❌ No |
| Use it for | values that grow or change | fixed values that belong together |

**Unpacking** puts each item into its own variable:

```python
region, city = location
```

⚠️ A tuple with **one** item needs a comma: `("prod",)` is a tuple, but `("prod")` is just a string.

Convert with `list()` and `tuple()` when you need to:

```python
envs_list = list(("dev", "staging", "prod"))
```

### 🌍 Where is this used in real projects?
- **Cloud:** fixed settings that must never change by mistake: `VALID_ENVS = ("dev", "staging", "prod")`
- **Cloud:** values that belong together: `(region, zone)`, `(host, port)`
- **GenAI:** an AI library may give back several values at once as a tuple, and you unpack them: `answer, tokens_used = result`

---

## 7. Real-world example: everything together

▶️ Code: [`07_real_world_example.py`](07_real_world_example.py) · Run: `python lesson-04-lists-tuples\07_real_world_example.py`

| Task | Tools used |
|---|---|
| Add and remove servers, print a sorted inventory | `append`, `remove`, `sorted`, `join`, `in` |
| Monthly cost report: total, average, most expensive month | tuple, `sum`, `max`, `index`, slicing |
| Build an AI chat history and send only the last 2 messages | `append`, `[-1]`, `[-2:]`, `"\n".join()` |
| Keep the top 3 search results (RAG) | `sorted(..., reverse=True)[:3]` |
| See that an embedding is just a list of numbers | `len()` |

Output:
```
Running servers (3): cache-1, db-1, web-1
Is db-1 running? True
Total: $2,991.45 | Average: $498.57
Most expensive month: Nov ($610.20)
Last 3 months: [480.0, 610.2, 575.0]
Messages so far: 3
Last message: User: CPU is at 95%.
Prompt sent to AI:
AI: Check CPU usage and disk space first.
User: CPU is at 95%.
Top 3 scores: [0.91, 0.88, 0.67]
Embedding has 4 numbers
```

💡 An **embedding** is how AI turns text into numbers so it can find similar meanings. It's just a (very long) list of floats — you'll use them in the GenAI lessons.

---

## ⚠️ Common mistakes

### 1. Index out of range
```python
❌ servers = ["web-1", "web-2"]
print(servers[5])
```
```
IndexError: list index out of range
```
```python
✅ print(servers[-1])     # last item, works for any length
```

### 2. Removing a value that isn't in the list
```python
❌ servers.remove("db-9")
```
```
ValueError: list.remove(x): x not in list
```
```python
✅ Check first with: "db-9" in servers
```
You'll learn to check before removing with `if` in Lesson 05.

### 3. Storing the result of `.sort()` 🔴 (no error!)
```python
❌ costs = [3, 1, 2].sort()
print(costs)     # None
```
```python
✅ costs = sorted([3, 1, 2])
print(costs)     # [1, 2, 3]
```
`.sort()` changes the list and gives back **nothing** (`None`). Use `sorted()` when you want a result.

### 4. `append` instead of `extend` 🔴 (no error!)
```python
❌ servers = ["web-1"]
servers.append(["web-2", "web-3"])
print(servers)     # ['web-1', ['web-2', 'web-3']]
```
```python
✅ servers.extend(["web-2", "web-3"])
print(servers)     # ['web-1', 'web-2', 'web-3']
```
`append` adds the whole list as **one** item.

### 5. Thinking `=` makes a copy 🔴 (no error!)
```python
❌ backup = servers
servers.clear()
print(backup)     # []  ← the backup is gone too!
```
```python
✅ backup = servers.copy()
```

### 6. Trying to change a tuple
```python
❌ location = ("ap-south-1", "Mumbai")
location[0] = "us-east-1"
```
```
TypeError: 'tuple' object does not support item assignment
```
```python
✅ location = ("us-east-1", "Virginia")     # create a new tuple
```

### 7. Wrong number of variables when unpacking
```python
❌ a, b = ("x", "y", "z")
```
```
ValueError: too many values to unpack (expected 2)
```
```python
✅ a, b, c = ("x", "y", "z")
```

### 8. `sum()` on numbers stored as text
```python
❌ print(sum(["10", "20"]))
```
```
TypeError: unsupported operand type(s) for +: 'int' and 'str'
```
```python
✅ print(sum([10, 20]))     # 30
```
Values from files or `split()` are text. You'll learn to convert a whole list at once with loops in Lesson 06.

---

## Quick recap

| Concept | Example |
|---|---|
| Create a list | `servers = ["web-1", "db-1"]`, `empty = []` |
| Length | `len(servers)` |
| Get / change an item | `servers[0]`, `servers[0] = "web-2"` |
| Slice | `servers[-3:]` |
| Add | `append()`, `insert()`, `extend()` |
| Remove | `remove()`, `pop()`, `del`, `clear()` |
| Math | `sum()`, `min()`, `max()` |
| Search | `in`, `count()`, `index()` |
| Sort | `sorted(x)` (new list), `x.sort()` (changes x) |
| Real copy | `x.copy()` |
| Tuple | `("ap-south-1", "Mumbai")` — can't be changed |
| Unpack | `region, city = location` |

---

## 🏋️ Exercises

Create each file inside the `lesson-04-lists-tuples` folder and run it. Try first, then check the solution.

### Exercise 1 — Shopping list 🟢 Easy
Create `ex1_shopping_list.py`. Start with `shopping = ["milk", "bread", "eggs"]`.
Add `"butter"` at the end, add `"coffee"` at the start, and remove `"bread"`. Print:
```
Items (4): ['coffee', 'milk', 'eggs', 'butter']
Sorted: butter, coffee, eggs, milk
First: coffee | Last: butter
```
✅ Solution: [`solutions/ex1_shopping_list.py`](solutions/ex1_shopping_list.py)

### Exercise 2 — Test scores 🟢 Easy
Create `ex2_scores.py` with `scores = [72, 95, 88, 64, 91]`. Print:
```
Highest: 95 | Lowest: 64
Average: 82.0
Top 2: [95, 91]
```
✅ Solution: [`solutions/ex2_scores.py`](solutions/ex2_scores.py)

### Exercise 3 — Server inventory 🟡 Medium
Create `ex3_server_inventory.py` with `servers = ["web-1", "web-2", "db-1"]`.
Add `"cache-1"`, remove `"web-2"`, then make a **real copy** called `backup` and add `"web-3"` only to the backup. Print:
```
Servers (3): cache-1, db-1, web-1
Is db-1 running? True
Is web-2 running? False
Backup list: ['web-1', 'db-1', 'cache-1', 'web-3']
```
✅ Solution: [`solutions/ex3_server_inventory.py`](solutions/ex3_server_inventory.py)

### Exercise 4 — AI chat history 🟡 Medium
Create `ex4_chat_history.py`. Start with an empty list and `append` these 4 messages:
```
User: How do I make my app faster?
AI: Add caching and check slow database queries.
User: Which cache should I use?
AI: Redis is a popular choice.
```
Then build a prompt from **only the last 2 messages**, one per line. Print:
```
Total messages: 4
First message: User: How do I make my app faster?
Prompt for the AI:
User: Which cache should I use?
AI: Redis is a popular choice.
```
✅ Solution: [`solutions/ex4_chat_history.py`](solutions/ex4_chat_history.py)

### Exercise 5 — Cloud cost report 🔴 Hard
Create `ex5_cost_report.py` with:
```python
MONTHS = ("Jan", "Feb", "Mar", "Apr", "May", "Jun")
costs = [250.0, 310.5, 290.0, 405.75, 380.0, 460.25]
```
Find the total, the average, the cheapest and most expensive months (by name!), the top 3 costs, and the growth from the first month to the last as a percentage. Print:
```
Total     : $2,096.50
Average   : $349.42
Cheapest  : Jan ($250.00)
Priciest  : Jun ($460.25)
Top 3     : [460.25, 405.75, 380.0]
Growth    : 84.1% from Jan to Jun
```
💡 Hint: `costs.index(max(costs))` gives the position of the biggest cost — use it to pick the month name.

✅ Solution: [`solutions/ex5_cost_report.py`](solutions/ex5_cost_report.py)

---

➡️ **Next:** Lesson 05 — `if` / `else`: making decisions in your code
