# Lesson 06 — Interview Questions & Answers

🌐 **English** | [हिंदी](interview-questions.hi.md) · ⬅️ [Back to lesson](README.md)

Levels: 🟢 Basic · 🟡 Intermediate · 🔴 Tricky

---

### 1. What is a loop? What loops does Python have? 🟢

<details>
<summary>👀 Show answer</summary>

A loop repeats a block of code. Python has two:
- `for` — repeats once for each item in a sequence (list, tuple, string, range...)
- `while` — repeats as long as a condition is `True`

</details>

---

### 2. When should you use `for` and when `while`? 🟢

<details>
<summary>👀 Show answer</summary>

- Use `for` when you have a collection or know how many times to repeat
- Use `while` when you repeat **until something happens** and don't know the count in advance (e.g. retry until a connection works)

</details>

---

### 3. What does `range(2, 10, 3)` produce? 🟢

<details>
<summary>👀 Show answer</summary>

`2, 5, 8`. It starts at 2, stops **before** 10, and steps by 3.

</details>

---

### 4. What is the difference between `break` and `continue`? 🟢

<details>
<summary>👀 Show answer</summary>

- `break` exits the loop completely
- `continue` skips the rest of the current round and moves to the next item

</details>

---

### 5. What is the `else` clause on a loop? 🔴

<details>
<summary>👀 Show answer</summary>

A loop can have an `else` block. It runs only if the loop finished **normally**, without hitting `break`:
```python
for s in servers:
    if s == "db-1":
        break
else:
    print("db-1 not found")
```
It's useful for "search and not found" logic.

</details>

---

### 6. What does `enumerate()` do? 🟢

<details>
<summary>👀 Show answer</summary>

It gives you both the index and the item while looping:
```python
for i, name in enumerate(["a", "b"], start=1):
    print(i, name)    # 1 a, 2 b
```
It's cleaner than `for i in range(len(items)):`.

</details>

---

### 7. What does `zip()` do? What if the lists have different lengths? 🟡

<details>
<summary>👀 Show answer</summary>

`zip()` pairs items from two or more lists:
```python
list(zip(["a", "b"], [1, 2]))    # [('a', 1), ('b', 2)]
```
If the lengths differ, `zip` **stops at the shortest list** — extra items are silently ignored.

</details>

---

### 8. What is a list comprehension? 🟢

<details>
<summary>👀 Show answer</summary>

A short way to build a list from another sequence in one line:
```python
squares = [n * n for n in range(5)]          # [0, 1, 4, 9, 16]
evens = [n for n in range(10) if n % 2 == 0]
```
Format: `[expression for item in sequence if condition]`.

</details>

---

### 9. When should you NOT use a list comprehension? 🟡

<details>
<summary>👀 Show answer</summary>

When the logic is complex (many conditions, nested loops, side effects like printing or sending requests). A normal loop is easier to read and debug. Comprehensions are for **building a list**, not for running actions.

</details>

---

### 10. What happens if you modify a list while looping over it? 🔴

<details>
<summary>👀 Show answer</summary>

Items can be **skipped** because the positions shift while the loop moves forward:
```python
nums = [1, 2, 2, 3]
for n in nums:
    if n == 2:
        nums.remove(n)
print(nums)    # [1, 2, 3]  ← one 2 is left
```
Fix: build a new list (`[n for n in nums if n != 2]`) or loop over a copy (`for n in nums.copy():`).

</details>

---

### 11. What is an infinite loop? How do you avoid it? 🟡

<details>
<summary>👀 Show answer</summary>

A loop whose condition never becomes `False`, so it runs forever. Avoid it by:
- changing the loop variable inside a `while` loop (`count -= 1`)
- having a maximum number of tries (`while attempt <= MAX_RETRIES`)
- using `break` when the goal is reached

Stop a running one with **Ctrl + C**.

</details>

---

### 12. Why does `for i in len(items):` fail? 🟡

<details>
<summary>👀 Show answer</summary>

`len()` returns a number, and you can't loop over a single number: `TypeError: 'int' object is not iterable`. Use `range(len(items))`, or better, loop over the items directly.

</details>

---

### 13. What does `+=` mean? 🟢

<details>
<summary>👀 Show answer</summary>

It's a shortcut: `total += x` is the same as `total = total + x`. It works with strings and lists too: `text += "!"`, `items += [4]`.

</details>

---

### 14. How do you loop over a list in reverse? 🟢

<details>
<summary>👀 Show answer</summary>

```python
for item in reversed(items):
for item in items[::-1]:
```

</details>

---

### 15. What is the time complexity of a nested loop over two lists of size n? 🔴

<details>
<summary>👀 Show answer</summary>

**O(n²)** — for each of the n outer items, the inner loop runs n times. With 1,000 items that's 1,000,000 rounds. Nested loops get slow quickly on big data.

</details>

---

### 16. What is `pass` used for inside a loop? 🟢

<details>
<summary>👀 Show answer</summary>

`pass` does nothing — it's a placeholder when a loop body is required but you have no code yet:
```python
for server in servers:
    pass    # TODO
```

</details>

---

### 17. What is the difference between a list comprehension and a generator expression? 🔴

<details>
<summary>👀 Show answer</summary>

- `[x * 2 for x in data]` builds the **whole list in memory** at once
- `(x * 2 for x in data)` creates a **generator** that makes one value at a time, only when needed

For very large data, generators save memory: `sum(x * 2 for x in data)`.

</details>

---

## 🌍 Real-world scenario questions

### 18. How would you retry an API call up to 3 times? 🟡

<details>
<summary>👀 Show answer</summary>

```python
MAX_RETRIES = 3
for attempt in range(1, MAX_RETRIES + 1):
    result = call_api()
    if result == "success":
        break
else:
    print("All retries failed")
```

</details>

### 19. You have a list of 10,000 documents but the AI API accepts only 100 per request. How do you send them? 🟡

<details>
<summary>👀 Show answer</summary>

Loop in **batches** using `range` with a step and slicing:
```python
BATCH = 100
for start in range(0, len(docs), BATCH):
    batch = docs[start:start + BATCH]
    send(batch)
```

</details>

### 20. A file has numbers stored as text, some invalid. How do you total the valid ones? 🟡

<details>
<summary>👀 Show answer</summary>

```python
total = 0
for value in values:
    if not value.isdigit():
        continue
    total += int(value)
```

</details>

### 21. How do you count how many log lines are errors? 🟢

<details>
<summary>👀 Show answer</summary>

```python
error_count = 0
for line in logs:
    if "ERROR" in line:
        error_count += 1
```
Or in one line: `sum(1 for line in logs if "ERROR" in line)`.

</details>

### 22. What is chunking in RAG, and why use overlap? 🔴

<details>
<summary>👀 Show answer</summary>

**Chunking** splits a long document into small pieces so each fits in the AI model's limit and can be searched separately. **Overlap** repeats a bit of the previous chunk at the start of the next one, so a sentence cut at a chunk boundary still appears whole in at least one chunk:
```python
for start in range(0, len(text), CHUNK_SIZE - OVERLAP):
    chunk = text[start:start + CHUNK_SIZE]
```

</details>
