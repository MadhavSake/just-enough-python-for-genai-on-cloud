# Lesson 07 — Dictionaries & Sets: Data with Labels

🌐 **English** | [हिंदी](README.hi.md)

🎯 **Interview prep:** [Interview questions & answers](interview-questions.md) for this lesson

A list remembers values by **position**: `server[0]`, `server[1]`... But what was at position 2 — the region or the CPU? A **dictionary** stores values with **labels**: `server["region"]`, `server["cpu"]`. This is how almost all real data looks: cloud settings, API responses, and every message you send to an AI model. You'll also learn **sets**, for keeping only unique values.

Each topic has its own file. Run them one by one, in order:

| # | Topic | File |
|---|---|---|
| 1 | Creating dictionaries | [`01_creating_dicts.py`](01_creating_dicts.py) |
| 2 | Adding, changing & removing | [`02_changing_dicts.py`](02_changing_dicts.py) |
| 3 | Looping & counting | [`03_looping_dicts.py`](03_looping_dicts.py) |
| 4 | Nested data (lists of dicts) | [`04_nested_data.py`](04_nested_data.py) |
| 5 | Sets | [`05_sets.py`](05_sets.py) |
| 6 | Useful dict tools | [`06_dict_tools.py`](06_dict_tools.py) |
| 7 | Real-world example | [`07_real_world_example.py`](07_real_world_example.py) |

```powershell
python lesson-07-dicts-sets\01_creating_dicts.py
```
After running each file, read its section below and match the output with the code.

---

## 1. Creating dictionaries

▶️ Code: [`01_creating_dicts.py`](01_creating_dicts.py) · Run: `python lesson-07-dicts-sets\01_creating_dicts.py`

A **dictionary** (`dict`) stores **key: value** pairs. Use curly brackets `{ }`:

```python
server = {
    "name": "web-1",
    "region": "ap-south-1",
    "cpu": 72.5,
    "running": True,
}
```

Get a value by its **key** (not by position):

```python
server["name"]     # 'web-1'
server["cpu"]      # 72.5
```

`get()` is the **safe** way: if the key is missing, it gives `None` or a default instead of an error:

```python
server.get("owner")               # None
server.get("owner", "unknown")    # 'unknown'
```

| Rule | Example |
|---|---|
| Keys must be **unique** | two `"name"` keys → the last one wins |
| Keys are **case-sensitive** | `"name"` and `"Name"` are different |
| Keys are usually strings | `"region"`, `"cpu"` |
| Values can be **anything** | text, numbers, `True`, lists, even other dicts |

An empty dict is `{}`, and `len(server)` counts the pairs (`4`).

### 🌍 Where is this used in real projects?
- **Cloud:** a server's details (`name`, `region`, `status`), app settings (`port`, `log_level`), resource **tags** (`{"owner": "team-a", "env": "prod"}`)
- **GenAI:** every message you send to an AI chat API is a dict: `{"role": "user", "content": "Hello"}`
- **GenAI:** settings for an AI call: `{"model": "...", "max_tokens": 500, "temperature": 0.7}`

---

## 2. Adding, changing & removing

▶️ Code: [`02_changing_dicts.py`](02_changing_dicts.py) · Run: `python lesson-07-dicts-sets\02_changing_dicts.py`

| Task | Code |
|---|---|
| Add a new key | `server["region"] = "ap-south-1"` |
| Change a value | `server["cpu"] = 88.0` (same syntax — if the key exists, it's replaced) |
| Add / change many | `server.update({"cpu": 91.0, "env": "prod"})` |
| Does a key exist? | `"env" in server` → `True` |
| Remove and get the value | `value = server.pop("env")` |
| Remove | `del server["region"]` |

**Merge** two dicts into a new one with `|`. If both have the same key, the **right side wins**:

```python
defaults = {"replicas": 1, "log_level": "INFO"}
overrides = {"replicas": 3}
config = defaults | overrides    # {'replicas': 3, 'log_level': 'INFO'}
```

💡 `in` checks the **keys**, not the values.

### 🌍 Where is this used in real projects?
- **Cloud:** start with default settings, then apply the settings for production on top: `DEFAULTS | PROD_OVERRIDES`
- **Cloud:** add a tag to a resource: `tags["owner"] = "platform-team"`
- **GenAI:** change one setting for a single AI call without touching the defaults: `params | {"temperature": 0}`

---

## 3. Looping & counting

▶️ Code: [`03_looping_dicts.py`](03_looping_dicts.py) · Run: `python lesson-07-dicts-sets\03_looping_dicts.py`

| Method | Gives you | Example result |
|---|---|---|
| `costs.keys()` | the keys | `['ec2', 's3', 'rds']` |
| `costs.values()` | the values | `[310.5, 45.2, 198.0]` |
| `costs.items()` | (key, value) pairs | `[('ec2', 310.5), ...]` |

The most common loop — keys **and** values together:

```python
for service, cost in costs.items():
    print(f"{service}: ${cost}")
```

A plain `for x in costs:` gives you only the **keys**.

**Counting with a dictionary** — a pattern you'll use all the time:

```python
counts = {}
for level in levels:
    counts[level] = counts.get(level, 0) + 1    # start at 0 if the key is new
# {'INFO': 2, 'ERROR': 3, 'WARNING': 1}
```

### 🌍 Where is this used in real projects?
- **Cloud:** print a cost report for every service; add up `sum(costs.values())`
- **Cloud:** count log lines per level, requests per status code, servers per region
- **GenAI:** count how many messages each role sent, or how many tokens each user used

---

## 4. Nested data (lists of dicts)

▶️ Code: [`04_nested_data.py`](04_nested_data.py) · Run: `python lesson-07-dicts-sets\04_nested_data.py`

Real data mixes lists and dicts. Read it **from left to right**, one step at a time:

**A list of dicts** — like a table where each dict is one row:
```python
servers = [
    {"name": "web-1", "cpu": 45},
    {"name": "web-2", "cpu": 93},
]
servers[1]["name"]       # item 1 → key "name" → 'web-2'
```

**A dict with a list inside:**
```python
team = {"name": "platform", "members": ["Asha", "Ravi"]}
team["members"][0]       # 'Asha'
```

**Dicts inside a dict** — grouped settings:
```python
config = {"database": {"host": "db.internal", "port": 5432}}
config["database"]["host"]    # 'db.internal'
```

**The format AI chat APIs use** — a list of message dicts:
```python
messages = [
    {"role": "system", "content": "You are a helpful cloud assistant."},
    {"role": "user", "content": "Why is my server slow?"},
]
messages.append({"role": "assistant", "content": "Check CPU and memory first."})
```

| Role | Who |
|---|---|
| `system` | instructions that set how the AI should behave |
| `user` | the person's messages |
| `assistant` | the AI's replies |

💡 This nested shape is exactly what **JSON** looks like — the text format almost every web API and cloud service uses. You'll read and write JSON files in a later lesson.

### 🌍 Where is this used in real projects?
- **Cloud:** a list of servers returned by a cloud API; a config file with sections (`app`, `database`)
- **GenAI:** the `messages` list above is sent to the AI on every call; the AI's response comes back as nested dicts, e.g. `response["usage"]["output_tokens"]`

---

## 5. Sets

▶️ Code: [`05_sets.py`](05_sets.py) · Run: `python lesson-07-dicts-sets\05_sets.py`

A **set** stores **unique** values with **no order**. Use curly brackets with values only:

```python
regions = {"ap-south-1", "us-east-1", "ap-south-1"}
print(len(regions))    # 2 — the duplicate is removed
```

The fastest way to remove duplicates from a list:
```python
sorted(set(["prod", "web", "prod", "api"]))    # ['api', 'prod', 'web']
```

| Task | Code |
|---|---|
| Add | `tags.add("db")` |
| Remove (no error if missing) | `tags.discard("web")` |
| Remove (error if missing) | `tags.remove("web")` |
| Check | `"prod" in tags` — very fast, even with millions of items |

**Set maths:**

| Operation | Symbol | Meaning | `{"python","nginx","redis"}` vs `{"python","postgres","redis"}` |
|---|---|---|---|
| Union | `a \| b` | in **either** | all 4 |
| Intersection | `a & b` | in **both** | `python`, `redis` |
| Difference | `a - b` | in `a` but **not** in `b` | `nginx` |

⚠️ `{}` is an empty **dict**. An empty set is `set()`.

⚠️ Sets have no order, so the printed order can change each time you run the code. Use `sorted()` when you need a stable order.

### 🌍 Where is this used in real projects?
- **Cloud:** find **missing** required tags: `REQUIRED_TAGS - set(resource_tags)`
- **Cloud:** compare two servers' installed packages; find which servers were added or removed between two lists
- **GenAI:** remove duplicate documents before sending them to the AI; check if a word is in a set of blocked words

---

## 6. Useful dict tools

▶️ Code: [`06_dict_tools.py`](06_dict_tools.py) · Run: `python lesson-07-dicts-sets\06_dict_tools.py`

**Build a dict from two lists** with `zip`:
```python
cpu_by_server = dict(zip(["web-1", "web-2", "db-1"], [45, 93, 78]))
```

**Dict comprehension** — build a dict in one line:
```python
busy = {name: cpu for name, cpu in cpu_by_server.items() if cpu > 50}
```

**Find the key with the biggest value:**
```python
max(cpu_by_server, key=cpu_by_server.get)    # 'web-2'
```

**Sort keys by their values** (biggest first):
```python
sorted(cpu_by_server, key=cpu_by_server.get, reverse=True)    # ['web-2', 'db-1', 'web-1']
```
💡 `key=cpu_by_server.get` tells Python: *"compare the keys using their values"*.

**Copy:** `=` does **not** copy a dict (same trap as lists). Use `.copy()`.

### 🌍 Where is this used in real projects?
- **Cloud:** find the most expensive service or busiest server; rank regions by cost
- **GenAI:** rank documents by their relevance score: `sorted(scores, key=scores.get, reverse=True)[:3]`

---

## 7. Real-world example: everything together

▶️ Code: [`07_real_world_example.py`](07_real_world_example.py) · Run: `python lesson-07-dicts-sets\07_real_world_example.py`

| Task | Tools used |
|---|---|
| Total cost per region from a server inventory | list of dicts, counting with `get()` |
| Check for missing required tags | set difference `-` |
| Default settings + production overrides | dict merge `\|`, `items()` |
| Build an AI chat conversation, count messages per role | list of message dicts, counting |
| Keep the system message + the last 2 messages | list slicing on dicts |
| Read token usage from a nested AI response | nested access `["usage"]["input_tokens"]` |

Output:
```
Cost by region: {'ap-south-1': 202.5, 'us-east-1': 62.5}
Busy servers: ['web-2']

Missing tags: ['cost-center']

  replicas = 3
  log_level = WARNING
  region = ap-south-1

Messages per role: {'system': 1, 'user': 2, 'assistant': 1}
Sent to AI:
  system: You are a concise cloud expert.
  assistant: It may be running out of memory.
  user: How do I check that?
Answer: Run kubectl describe pod. (tokens used: 61)
```

💡 Real AI apps keep the **system message** (the AI's instructions) and drop old messages when a conversation gets long — that's exactly what `[messages[0]] + messages[-2:]` does.

---

## ⚠️ Common mistakes

### 1. Reading a key that doesn't exist
```python
❌ server = {"name": "web-1"}
print(server["owner"])
```
```
KeyError: 'owner'
```
```python
✅ print(server.get("owner", "unknown"))
```

### 2. Wrong letter case in the key
```python
❌ print(server["Name"])
```
```
KeyError: 'Name'
```
```python
✅ print(server["name"])
```

### 3. Using a list as a key
```python
❌ d = {["a"]: 1}
```
```
TypeError: unhashable type: 'list'
```
```python
✅ d = {("a",): 1}     # a tuple works, because it can't change
```
Keys must be values that can't change: strings, numbers or tuples.

### 4. Removing keys while looping over the dict
```python
❌ for k in d:
    if k == "a":
        del d[k]
```
```
RuntimeError: dictionary changed size during iteration
```
```python
✅ d = {k: v for k, v in d.items() if k != "a"}
```

### 5. Trying to use an index on a set
```python
❌ regions = {"ap-south-1", "us-east-1"}
print(regions[0])
```
```
TypeError: 'set' object is not subscriptable
```
```python
✅ print(sorted(regions)[0])     # turn it into a sorted list first
```

### 6. `remove()` on a set item that's missing
```python
❌ tags.remove("z")
```
```
KeyError: 'z'
```
```python
✅ tags.discard("z")     # no error
```

### 7. `{}` is a dict, not a set
```python
❌ tags = {}
tags.add("prod")
```
```
AttributeError: 'dict' object has no attribute 'add'
```
```python
✅ tags = set()
tags.add("prod")
```

### 8. Duplicate keys 🔴 (no error, data lost!)
```python
❌ d = {"env": "dev", "env": "prod"}
print(d)     # {'env': 'prod'} — "dev" silently disappeared
```
Each key can appear only once; the last value wins. Check your keys when you copy-paste.

### 9. Looping gives only keys 🔴 (no error, values missing!)
```python
❌ for x in costs:
    print(x)          # ec2, s3 — no costs!
```
```python
✅ for service, cost in costs.items():
    print(service, cost)
```

---

## Quick recap

| Concept | Example |
|---|---|
| Create a dict | `server = {"name": "web-1", "cpu": 72.5}` |
| Get a value | `server["name"]`, `server.get("owner", "unknown")` |
| Add / change | `server["env"] = "prod"`, `server.update({...})` |
| Key exists? | `"env" in server` |
| Remove | `server.pop("env")`, `del server["env"]` |
| Merge | `defaults \| overrides` |
| Loop | `for key, value in d.items():` |
| Count | `counts[x] = counts.get(x, 0) + 1` |
| Nested | `servers[0]["name"]`, `config["db"]["host"]` |
| Create a set | `{"a", "b"}`, `set(my_list)`, empty: `set()` |
| Set maths | `a \| b`, `a & b`, `a - b` |
| Key with max value | `max(d, key=d.get)` |
| Dict comprehension | `{k: v for k, v in d.items() if v > 50}` |

---

## 🏋️ Exercises

Create each file inside the `lesson-07-dicts-sets` folder and run it. Try first, then check the solution.

### Exercise 1 — Student profile 🟢 Easy
Create `ex1_student_profile.py` with `student = {"name": "Alex", "age": 21, "course": "Python"}`.
Change the age to 22, add `"city": "Pune"`, and get `"email"` safely with a default of `"not provided"`. Print:
```
name   : Alex
age    : 22
course : Python
city   : Pune
email  : not provided
Fields : 4
```
✅ Solution: [`solutions/ex1_student_profile.py`](solutions/ex1_student_profile.py)

### Exercise 2 — Unique and shared tags 🟢 Easy
Create `ex2_unique_tags.py` with:
```python
server_a_tags = ["prod", "web", "nginx", "prod", "public", "web"]
server_b_tags = ["prod", "db", "postgres", "private", "db"]
```
Use sets to print:
```
Server A unique tags : ['nginx', 'prod', 'public', 'web'] (4)
Server B unique tags : ['db', 'postgres', 'private', 'prod'] (4)
Shared tags          : ['prod']
Only on A            : ['nginx', 'public', 'web']
All tags             : ['db', 'nginx', 'postgres', 'private', 'prod', 'public', 'web']
```
✅ Solution: [`solutions/ex2_unique_tags.py`](solutions/ex2_unique_tags.py)

### Exercise 3 — Log level counter 🟡 Medium
Create `ex3_log_level_counter.py` with:
```python
logs = [
    "10:00:01 INFO server started",
    "10:00:04 ERROR database timeout",
    "10:00:07 INFO request ok",
    "10:00:09 WARNING slow response",
    "10:00:12 ERROR disk full",
    "10:00:15 ERROR database timeout",
    "10:00:20 INFO request ok",
    "10:00:25 ERROR disk full",
]
```
Count each level with a dict, print them from most to least common, and print the most common level:
```
Counts: {'INFO': 3, 'ERROR': 4, 'WARNING': 1}
ERROR    4
INFO     3
WARNING  1
Most common: ERROR
```
✅ Solution: [`solutions/ex3_log_level_counter.py`](solutions/ex3_log_level_counter.py)

### Exercise 4 — Tag compliance report 🟡 Medium
Create `ex4_tag_compliance.py` with:
```python
REQUIRED_TAGS = {"owner", "env", "cost-center"}
resources = [
    {"id": "i-001", "tags": {"owner": "team-a", "env": "prod", "cost-center": "cc-10"}},
    {"id": "i-002", "tags": {"owner": "team-b"}},
    {"id": "bucket-logs", "tags": {"env": "dev", "cost-center": "cc-20"}},
]
```
For each resource, find the missing tags (sorted) and count the compliant ones. Print:
```
i-001        OK
i-002        MISSING: cost-center, env
bucket-logs  MISSING: owner
Compliant: 1/3
```
💡 Hint: `set(r["tags"])` gives you the set of tag **keys**.

✅ Solution: [`solutions/ex4_tag_compliance.py`](solutions/ex4_tag_compliance.py)

### Exercise 5 — AI chat message manager 🔴 Hard
Create `ex5_chat_messages.py`. Start with:
```python
MAX_RECENT = 2
messages = [{"role": "system", "content": "You are a helpful DevOps assistant."}]
conversation = [
    ("user", "How do I scale my app?"),
    ("assistant", "Increase the number of replicas."),
    ("user", "Can it scale automatically?"),
    ("assistant", "Yes, use a horizontal autoscaler."),
]
```
1. Loop over `conversation` and append each one to `messages` as a dict with `role` and `content`
2. Count the **words** each role wrote
3. Keep the system message + the last `MAX_RECENT` messages
4. Use a **set comprehension** (`{... for ...}`) to find which roles are in the trimmed list

Print:
```
Total messages : 5
Words per role : {'system': 6, 'user': 10, 'assistant': 10}
Trimmed to     : 3 messages
Roles in trim  : ['assistant', 'system', 'user']
Prompt:
[system] You are a helpful DevOps assistant.
[user] Can it scale automatically?
[assistant] Yes, use a horizontal autoscaler.
```
✅ Solution: [`solutions/ex5_chat_messages.py`](solutions/ex5_chat_messages.py)

---

➡️ **Next:** Lesson 08 — Functions: writing reusable code
