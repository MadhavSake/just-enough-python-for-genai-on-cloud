# Lesson 05 — Interview Questions & Answers

🌐 **English** | [हिंदी](interview-questions.hi.md) · ⬅️ [Back to lesson](README.md)

Levels: 🟢 Basic · 🟡 Intermediate · 🔴 Tricky

---

### 1. What is the difference between `=` and `==`? 🟢

<details>
<summary>👀 Show answer</summary>

- `=` is **assignment**: it stores a value in a variable (`x = 5`)
- `==` is **comparison**: it checks if two values are equal and returns `True` or `False` (`x == 5`)

</details>

---

### 2. What are the comparison operators in Python? 🟢

<details>
<summary>👀 Show answer</summary>

`==` (equal), `!=` (not equal), `>`, `<`, `>=`, `<=`. They all return a `bool`.

</details>

---

### 3. How does `if` / `elif` / `else` work? 🟢

<details>
<summary>👀 Show answer</summary>

Python checks the conditions **from top to bottom** and runs the block of the **first** condition that is `True`. The rest are skipped. If none are `True`, the `else` block runs (if there is one).

</details>

---

### 4. Why is indentation important in Python? 🟢

<details>
<summary>👀 Show answer</summary>

Python uses indentation (spaces at the start of a line) to decide which lines belong to a block like `if`, `else` or a loop. Other languages use `{ }`. Wrong indentation gives an `IndentationError` or, worse, runs code in the wrong place. The standard is 4 spaces per level (PEP 8).

</details>

---

### 5. Is `else` required after `if`? Can you have `elif` without `else`? 🟢

<details>
<summary>👀 Show answer</summary>

No, `else` is optional. You can have `if` alone, `if` + `elif` (any number), with or without a final `else`.

</details>

---

### 6. What do `and`, `or` and `not` do? 🟢

<details>
<summary>👀 Show answer</summary>

- `and` → `True` only if **both** sides are `True`
- `or` → `True` if **at least one** side is `True`
- `not` → flips `True` to `False` and the other way round

</details>

---

### 7. What is short-circuit evaluation? 🟡

<details>
<summary>👀 Show answer</summary>

Python stops checking as soon as it knows the answer:
- In `A and B`, if `A` is `False`, `B` is **never checked**
- In `A or B`, if `A` is `True`, `B` is **never checked**

This lets you write safe checks:
```python
if items and items[0] == "web-1":   # items[0] is only checked if the list isn't empty
```

</details>

---

### 8. What are truthy and falsy values? 🟡

<details>
<summary>👀 Show answer</summary>

In an `if`, every value acts as `True` or `False`:
- **Falsy:** `False`, `None`, `0`, `0.0`, `""`, `[]`, `()`, `{}`
- **Truthy:** everything else, e.g. `"no"`, `-1`, `[0]`

So `if my_list:` means "if the list is not empty".

</details>

---

### 9. Why is `if env == "dev" or "prod":` always `True`? 🔴

<details>
<summary>👀 Show answer</summary>

Python reads it as `(env == "dev") or ("prod")`. The second part is just the string `"prod"`, which is non-empty and therefore truthy. Correct versions:
```python
if env == "dev" or env == "prod":
if env in ("dev", "prod"):
```

</details>

---

### 10. What is the difference between `==` and `is`? 🔴

<details>
<summary>👀 Show answer</summary>

- `==` checks if two values are **equal**
- `is` checks if two names point to the **same object** in memory

```python
a = [1, 2]
b = [1, 2]
a == b    # True  (same values)
a is b    # False (two different lists)
```
Use `is` only to check for `None` (`x is None`), and `==` for everything else.

</details>

---

### 11. How do you check if a variable has no value? 🟢

<details>
<summary>👀 Show answer</summary>

```python
if value is None:
```
Use `is None` (not `== None`) — it's the recommended style and always correct.

</details>

---

### 12. What is a conditional expression (ternary operator)? 🟡

<details>
<summary>👀 Show answer</summary>

A one-line `if` that chooses between two values:
```python
status = "FULL" if disk > 80 else "OK"
```
Format: `value_if_true if condition else value_if_false`. Good for simple choices; use a normal `if` for anything complex.

</details>

---

### 13. What does `50 <= cpu <= 90` mean? 🟡

<details>
<summary>👀 Show answer</summary>

It's a **chained comparison**, the same as `50 <= cpu and cpu <= 90`. It checks if `cpu` is within a range.

</details>

---

### 14. Does the order of `elif` conditions matter? 🟡

<details>
<summary>👀 Show answer</summary>

Yes. Only the first `True` block runs. With `cpu = 95`:
```python
if cpu > 50:   status = "NORMAL"     # matches first → wrong
elif cpu > 90: status = "CRITICAL"   # never reached
```
Put the **strictest** condition first.

</details>

---

### 15. What does `pass` do? 🟡

<details>
<summary>👀 Show answer</summary>

It does nothing. It's a placeholder when Python needs a block but you have nothing to write yet:
```python
if env == "dev":
    pass   # TODO: add dev settings later
```

</details>

---

### 16. Does Python have a `switch` statement? 🔴

<details>
<summary>👀 Show answer</summary>

Not a classic `switch`. Since Python 3.10, there is **`match` / `case`**:
```python
match status_code:
    case 200:
        print("OK")
    case 404:
        print("Not found")
    case _:
        print("Other")
```
For simple checks, most code still uses `if` / `elif`.

</details>

---

### 17. How do you check if a value is in a list of allowed values? 🟢

<details>
<summary>👀 Show answer</summary>

```python
if region in ("ap-south-1", "us-east-1"):
if env not in VALID_ENVS:
```

</details>

---

## 🌍 Real-world scenario questions

### 18. How would you write an alert with three levels based on CPU usage? 🟢

<details>
<summary>👀 Show answer</summary>

```python
if cpu > 90:
    level = "CRITICAL"
elif cpu > 75:
    level = "WARNING"
else:
    level = "OK"
```

</details>

### 19. Your script must stop if a required setting like an API key is missing. How do you check it? 🟡

<details>
<summary>👀 Show answer</summary>

```python
if api_key is None or api_key == "":
    print("API key is missing")
```
Shorter, using falsy values: `if not api_key:` (covers both `None` and `""`).

</details>

### 20. An AI sometimes returns an empty answer or only spaces. How do you detect that? 🟡

<details>
<summary>👀 Show answer</summary>

```python
if not answer.strip():
    print("Empty answer, try again")
```
`strip()` removes the spaces; an empty string is falsy.

</details>

### 21. How do you send an alert only for production servers with high CPU? 🟢

<details>
<summary>👀 Show answer</summary>

```python
if env == "prod" and cpu > 90:
    send_alert()
```

</details>

### 22. How would you choose a cheaper AI model for short questions and a bigger one for long questions? 🟡

<details>
<summary>👀 Show answer</summary>

```python
model = "small-model" if len(question.split()) < 20 else "large-model"
```
Smaller models are faster and cheaper, so this saves money on easy questions.

</details>
