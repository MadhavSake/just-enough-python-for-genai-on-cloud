# Lesson 07 — Interview Questions & Answers

🌐 **English** | [हिंदी](interview-questions.hi.md) · ⬅️ [Back to lesson](README.md)

Levels: 🟢 Basic · 🟡 Intermediate · 🔴 Tricky

---

### 1. What is a dictionary in Python? 🟢

<details>
<summary>👀 Show answer</summary>

A dictionary (`dict`) stores **key: value** pairs. You look up values by key, not by position:
```python
server = {"name": "web-1", "cpu": 72.5}
server["name"]    # 'web-1'
```
Since Python 3.7, dicts keep the order in which keys were added.

</details>

---

### 2. What is the difference between `d["key"]` and `d.get("key")`? 🟢

<details>
<summary>👀 Show answer</summary>

- `d["key"]` raises a **`KeyError`** if the key is missing
- `d.get("key")` returns **`None`** (or a default you give: `d.get("key", 0)`)

Use `get()` when a missing key is normal.

</details>

---

### 3. What types can be dictionary keys? 🟡

<details>
<summary>👀 Show answer</summary>

Only **hashable** (immutable) types: strings, numbers, tuples (of immutable values), `True`/`False`. Lists, dicts and sets can't be keys — they raise `TypeError: unhashable type`. Values can be any type.

</details>

---

### 4. What happens if you use the same key twice? 🟢

<details>
<summary>👀 Show answer</summary>

The **last value wins**, silently:
```python
{"env": "dev", "env": "prod"}    # {'env': 'prod'}
```

</details>

---

### 5. How do you loop over a dictionary? 🟢

<details>
<summary>👀 Show answer</summary>

```python
for key in d:                    # keys only
for value in d.values():         # values only
for key, value in d.items():     # both (most common)
```

</details>

---

### 6. How do you merge two dictionaries? 🟡

<details>
<summary>👀 Show answer</summary>

```python
merged = a | b          # Python 3.9+, new dict
merged = {**a, **b}     # older syntax, new dict
a.update(b)             # changes a in place
```
In all cases, if a key is in both, **`b`'s value wins**.

</details>

---

### 7. How do you count how often each item appears? 🟡

<details>
<summary>👀 Show answer</summary>

```python
counts = {}
for item in items:
    counts[item] = counts.get(item, 0) + 1
```
The standard library also has `collections.Counter(items)`, which does this for you.

</details>

---

### 8. What is a set? How is it different from a list? 🟢

<details>
<summary>👀 Show answer</summary>

| | List | Set |
|---|---|---|
| Duplicates | allowed | **removed** |
| Order | kept | **no order** |
| Indexing (`x[0]`) | yes | **no** |
| `in` check speed | slow on big lists | **very fast** |

</details>

---

### 9. How do you remove duplicates from a list? 🟢

<details>
<summary>👀 Show answer</summary>

```python
unique = list(set(items))         # order is lost
unique = list(dict.fromkeys(items))   # keeps the original order
```

</details>

---

### 10. What are union, intersection and difference? 🟢

<details>
<summary>👀 Show answer</summary>

```python
a | b    # union: in a or b
a & b    # intersection: in both
a - b    # difference: in a but not in b
a ^ b    # symmetric difference: in one but not both
```

</details>

---

### 11. What is the difference between `remove()` and `discard()` on a set? 🟢

<details>
<summary>👀 Show answer</summary>

Both remove an item. If the item is **missing**, `remove()` raises a `KeyError` and `discard()` does nothing.

</details>

---

### 12. How do you create an empty set? 🔴

<details>
<summary>👀 Show answer</summary>

`set()`. Writing `{}` creates an empty **dict**, not a set.

</details>

---

### 13. Why is checking `x in my_set` faster than `x in my_list`? 🔴

<details>
<summary>👀 Show answer</summary>

Sets (and dict keys) use a **hash table**: Python calculates where the value should be and jumps straight there — about the same speed no matter the size (**O(1)**). A list has to check items one by one (**O(n)**). For large data or repeated checks, use a set.

</details>

---

### 14. What is a dictionary comprehension? 🟡

<details>
<summary>👀 Show answer</summary>

A one-line way to build a dict:
```python
squares = {n: n * n for n in range(4)}           # {0: 0, 1: 1, 2: 4, 3: 9}
busy = {k: v for k, v in cpu.items() if v > 80}
```

</details>

---

### 15. How do you find the key with the highest value? 🟡

<details>
<summary>👀 Show answer</summary>

```python
max(d, key=d.get)
```
And to sort keys by value: `sorted(d, key=d.get, reverse=True)`.

</details>

---

### 16. What happens if you change a dict while looping over it? 🔴

<details>
<summary>👀 Show answer</summary>

Adding or removing keys during the loop raises `RuntimeError: dictionary changed size during iteration`. Loop over a copy (`for k in list(d):`) or build a new dict with a comprehension. Changing **values** of existing keys is fine.

</details>

---

### 17. Does `copy()` on a dict copy nested lists inside it? 🔴

<details>
<summary>👀 Show answer</summary>

No — `.copy()` is a **shallow copy**. Nested lists/dicts are still shared. Use `copy.deepcopy(d)` for a fully independent copy.

</details>

---

### 18. What does `dict(zip(keys, values))` do? 🟢

<details>
<summary>👀 Show answer</summary>

Builds a dict by pairing two lists:
```python
dict(zip(["a", "b"], [1, 2]))    # {'a': 1, 'b': 2}
```

</details>

---

## 🌍 Real-world scenario questions

### 19. What format do AI chat APIs expect for a conversation? 🟢

<details>
<summary>👀 Show answer</summary>

A **list of dicts**, each with a `role` and `content`:
```python
messages = [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "Hello"},
]
```
`system` sets the AI's behaviour, `user` is the person, `assistant` is the AI's reply.

</details>

### 20. How do you find which required tags are missing from a resource? 🟡

<details>
<summary>👀 Show answer</summary>

Use set difference on the tag keys:
```python
missing = REQUIRED_TAGS - set(resource["tags"])
```

</details>

### 21. How would you combine default settings with environment-specific settings? 🟡

<details>
<summary>👀 Show answer</summary>

```python
config = DEFAULTS | PROD_OVERRIDES
```
Production values replace defaults; everything else keeps its default.

</details>

### 22. An AI response is `{"usage": {"input_tokens": 52, "output_tokens": 9}}`. How do you get the total tokens safely, even if a field is missing? 🔴

<details>
<summary>👀 Show answer</summary>

```python
usage = response.get("usage", {})
total = usage.get("input_tokens", 0) + usage.get("output_tokens", 0)
```
Chaining `get()` with sensible defaults avoids a `KeyError` if the API leaves out a field.

</details>

### 23. How do you total cloud costs per region from a list of servers? 🟡

<details>
<summary>👀 Show answer</summary>

```python
cost_by_region = {}
for s in servers:
    cost_by_region[s["region"]] = cost_by_region.get(s["region"], 0) + s["cost"]
```

</details>
