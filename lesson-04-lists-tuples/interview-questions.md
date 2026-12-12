# Lesson 04 — Interview Questions & Answers

🌐 **English** | [हिंदी](interview-questions.hi.md) · ⬅️ [Back to lesson](README.md)

Levels: 🟢 Basic · 🟡 Intermediate · 🔴 Tricky

---

### 1. What is a list in Python? 🟢

<details>
<summary>👀 Show answer</summary>

A list is an **ordered, mutable** collection of items, written in square brackets:
```python
servers = ["web-1", "db-1", "cache-1"]
```
It keeps the order you add items in, allows duplicates, and can be changed.

</details>

---

### 2. What is the difference between a list and a tuple? 🟢

<details>
<summary>👀 Show answer</summary>

| | List | Tuple |
|---|---|---|
| Syntax | `[1, 2, 3]` | `(1, 2, 3)` |
| Mutable? | Yes | No |
| Use for | values that change | fixed values that belong together |
| Speed / memory | slightly slower, more memory | slightly faster, less memory |

</details>

---

### 3. What does "mutable" mean? Are strings mutable? 🟢

<details>
<summary>👀 Show answer</summary>

Mutable means it **can be changed after it's created**. Lists are mutable. Strings and tuples are **immutable**:
```python
servers[0] = "web-9"    # OK for a list
"abc"[0] = "x"          # TypeError for a string
```

</details>

---

### 4. What is the difference between `append()` and `extend()`? 🟡

<details>
<summary>👀 Show answer</summary>

- `append(x)` adds `x` as **one** item, even if `x` is a list
- `extend(x)` adds **each item** of `x`

```python
a = [1]; a.append([2, 3])    # [1, [2, 3]]
b = [1]; b.extend([2, 3])    # [1, 2, 3]
```

</details>

---

### 5. What is the difference between `remove()`, `pop()` and `del`? 🟡

<details>
<summary>👀 Show answer</summary>

| | Removes by | Gives back the item? | If not found |
|---|---|---|---|
| `remove(value)` | value (first match) | No | `ValueError` |
| `pop(index)` | position (default: last) | **Yes** | `IndexError` |
| `del list[index]` | position (or a slice) | No | `IndexError` |

</details>

---

### 6. What is the difference between `sort()` and `sorted()`? 🟡

<details>
<summary>👀 Show answer</summary>

- `list.sort()` sorts the list **in place** and returns `None`
- `sorted(list)` returns a **new** sorted list and leaves the original unchanged

`sorted()` also works on tuples and strings. Both accept `reverse=True`.

</details>

---

### 7. What does `x = [3, 1, 2].sort()` give? 🔴

<details>
<summary>👀 Show answer</summary>

`x` is **`None`**, because `sort()` changes the list in place and returns nothing. Use `x = sorted([3, 1, 2])` instead.

</details>

---

### 8. Why does changing `b` also change `a` here? 🔴

<details>
<summary>👀 Show answer</summary>

```python
a = [1, 2]
b = a
b.append(3)
print(a)    # [1, 2, 3]
```
`b = a` doesn't copy the list. Both names **refer to the same list** in memory. Make a copy with `a.copy()`, `a[:]` or `list(a)`.

</details>

---

### 9. What is the difference between a shallow copy and a deep copy? 🔴

<details>
<summary>👀 Show answer</summary>

- A **shallow copy** (`.copy()`, `[:]`) copies the outer list, but nested lists inside are still **shared**
- A **deep copy** (`copy.deepcopy()`) copies everything, including nested lists

```python
import copy
a = [[1, 2], [3]]
b = a.copy()
b[0].append(99)
print(a)    # [[1, 2, 99], [3]]  ← the inner list is shared

c = copy.deepcopy(a)    # fully independent
```

</details>

---

### 10. How do you get the last item of a list? The last 3? 🟢

<details>
<summary>👀 Show answer</summary>

```python
items[-1]     # last item
items[-3:]    # last 3 items
```

</details>

---

### 11. How do you reverse a list? 🟢

<details>
<summary>👀 Show answer</summary>

Three ways:
```python
items.reverse()          # in place
items[::-1]              # new reversed list
list(reversed(items))    # new reversed list
```

</details>

---

### 12. How do you find the position of an item? 🟢

<details>
<summary>👀 Show answer</summary>

`items.index(value)` returns the first position. It raises `ValueError` if the value isn't there, so check with `in` first.

</details>

---

### 13. How do you create a tuple with one item? 🔴

<details>
<summary>👀 Show answer</summary>

Add a comma: `("prod",)`. Without it, `("prod")` is just a string in brackets.

</details>

---

### 14. What is tuple unpacking? 🟡

<details>
<summary>👀 Show answer</summary>

Putting each item of a tuple (or list) into its own variable in one line:
```python
region, city = ("ap-south-1", "Mumbai")
```
The number of variables must match the number of items, otherwise you get a `ValueError`.

</details>

---

### 15. Can a tuple contain a list? Can that list be changed? 🔴

<details>
<summary>👀 Show answer</summary>

Yes and yes. The tuple itself can't be changed (you can't replace its items), but a **mutable object inside it** can still change:
```python
t = ("web", [1, 2])
t[1].append(3)    # works: ('web', [1, 2, 3])
t[1] = [9]        # TypeError
```

</details>

---

### 16. When should you use a tuple instead of a list? 🟡

<details>
<summary>👀 Show answer</summary>

- When values **must not change**: fixed settings like `("dev", "staging", "prod")`
- When values **belong together** as one record: `(host, port)`, `(latitude, longitude)`
- When you need it as a **dictionary key** (lists can't be keys; you'll see this in a later lesson)

</details>

---

### 17. How do you find the sum, minimum, maximum and average of a list of numbers? 🟢

<details>
<summary>👀 Show answer</summary>

```python
sum(nums), min(nums), max(nums)
sum(nums) / len(nums)    # average
```

</details>

---

### 18. What happens with `sorted([3, "a", 1])`? 🔴

<details>
<summary>👀 Show answer</summary>

`TypeError: '<' not supported between instances of 'str' and 'int'`. Python can't compare text with numbers, so mixed lists can't be sorted.

</details>

---

## 🌍 Real-world scenario questions

### 19. You have a list of monthly cloud costs. How do you find which month was the most expensive? 🟡

<details>
<summary>👀 Show answer</summary>

Find the biggest value, then its position, and use that position on the list of month names:
```python
MONTHS[costs.index(max(costs))]
```

</details>

### 20. An AI model can only accept a limited amount of text. How do you send only the latest 5 chat messages? 🟡

<details>
<summary>👀 Show answer</summary>

```python
recent = chat_history[-5:]
prompt = "\n".join(recent)
```

</details>

### 21. A search returns relevance scores for 10 documents. How do you keep the best 3? 🟢

<details>
<summary>👀 Show answer</summary>

```python
top_3 = sorted(scores, reverse=True)[:3]
```

</details>

### 22. You keep a "before" list of servers, then update the working list. Later both lists show the same changes. What went wrong? 🟡

<details>
<summary>👀 Show answer</summary>

The "before" list was created with `before = servers`, which points to the same list. Use `before = servers.copy()`.

</details>

### 23. What is an embedding, in terms of Python data types? 🟢

<details>
<summary>👀 Show answer</summary>

A **list of floats** (often hundreds or thousands of numbers) that represents the meaning of a text. AI apps compare these lists to find similar texts.

</details>
