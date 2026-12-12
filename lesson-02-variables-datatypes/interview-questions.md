# Lesson 02 — Interview Questions & Answers

🌐 **English** | [हिंदी](interview-questions.hi.md) · ⬅️ [Back to lesson](README.md)

Levels: 🟢 Basic · 🟡 Intermediate · 🔴 Tricky

---

### 1. What is a variable in Python? 🟢

<details>
<summary>👀 Show answer</summary>

A variable is a **name that refers to a value** stored in memory. You create it with `=`:
```python
region = "ap-south-1"
```
You don't declare a type first — Python creates the variable the moment you assign a value.

</details>

---

### 2. What are the basic data types in Python? 🟢

<details>
<summary>👀 Show answer</summary>

| Type | Example |
|---|---|
| `int` | `10` |
| `float` | `3.14` |
| `str` | `"hello"` |
| `bool` | `True`, `False` |

(Later you'll also use `list`, `tuple`, `dict`, `set` and `None`.)

</details>

---

### 3. What does "Python is dynamically typed" mean? 🟡

<details>
<summary>👀 Show answer</summary>

The type belongs to the **value**, not the variable. The same variable can hold different types at different times, and Python checks types while the program runs:
```python
x = 5        # int
x = "five"   # now str - this is allowed
```
In statically typed languages like Java, you must declare the type and it cannot change.

</details>

---

### 4. How do you check the type of a variable? 🟢

<details>
<summary>👀 Show answer</summary>

Use `type()`:
```python
type(3.5)    # <class 'float'>
```
To check if a value is a certain type, use `isinstance()`:
```python
isinstance(3.5, float)   # True
```

</details>

---

### 5. What is the difference between `/` and `//`? 🟢

<details>
<summary>👀 Show answer</summary>

- `/` is normal division and **always returns a float**: `7 / 2` → `3.5`, `6 / 2` → `3.0`
- `//` is floor division and **drops the decimal part** (rounds down): `7 // 2` → `3`

</details>

---

### 6. What does the `%` operator do? Give a real use. 🟢

<details>
<summary>👀 Show answer</summary>

`%` (modulo) returns the **remainder**: `7 % 2` → `1`.
Real uses:
- Check even/odd: `n % 2 == 0`
- Run something every Nth time: `if attempt % 10 == 0: print("still retrying...")`

</details>

---

### 7. What is type conversion? Why is it needed? 🟢

<details>
<summary>👀 Show answer</summary>

Changing a value from one type to another using `int()`, `float()`, `str()`, `bool()`.
It's needed because user input, files, environment variables and API responses usually give you **text**. You must convert before doing math:
```python
replicas = int("3")
```

</details>

---

### 8. What is the difference between implicit and explicit type conversion? 🟡

<details>
<summary>👀 Show answer</summary>

- **Implicit:** Python converts automatically when it's safe: `3 + 2.5` → `5.5` (int becomes float)
- **Explicit:** you convert yourself: `int("3")`, `str(100)`

Python never converts text to a number automatically — that's why `"3" + 1` fails.

</details>

---

### 9. What happens when you run `"5" + 1`? 🟢

<details>
<summary>👀 Show answer</summary>

You get a **`TypeError`**: you can't add a `str` and an `int`.
Fix it depending on what you want:
```python
int("5") + 1     # 6     (math)
"5" + str(1)     # "51"  (joining text)
```

</details>

---

### 10. What does `int(9.99)` return? Is it the same as `round(9.99)`? 🟡

<details>
<summary>👀 Show answer</summary>

- `int(9.99)` → `9` — it **cuts off** the decimal part
- `round(9.99)` → `10` — it **rounds** to the nearest number

</details>

---

### 11. What happens with `int("3.5")`? 🔴

<details>
<summary>👀 Show answer</summary>

**`ValueError`** — `int()` can't convert text that contains a decimal point.
Convert in two steps:
```python
int(float("3.5"))   # 3
```

</details>

---

### 12. What is an f-string? Why is it preferred? 🟢

<details>
<summary>👀 Show answer</summary>

A string with `f` before the quotes, where `{ }` holds variables or expressions:
```python
f"Cost: {cost:.2f}"
```
Preferred because it is **more readable** than joining with `+`, it converts values to text automatically, and it supports formatting like `:.2f`, `:,` and `%`.

</details>

---

### 13. Why is `0.1 + 0.2` not exactly `0.3`? 🔴

<details>
<summary>👀 Show answer</summary>

```python
0.1 + 0.2   # 0.30000000000000004
```
Floats are stored in binary, and some decimals (like 0.1) can't be stored exactly, so tiny errors appear.
- For display, format it: `f"{0.1 + 0.2:.2f}"` → `0.30`
- For money where exactness matters, use the `decimal` module.

</details>

---

### 14. What does `True + True` return? 🔴

<details>
<summary>👀 Show answer</summary>

`2`. In Python, `bool` is a subtype of `int`: `True` behaves like `1` and `False` like `0`.
That's why `sum([True, False, True])` → `2` — a handy way to count how many checks passed.

</details>

---

### 15. Which values are "falsy" in Python? 🟡

<details>
<summary>👀 Show answer</summary>

Values that become `False` with `bool()`:
`0`, `0.0`, `""` (empty string), `None`, `False`, and empty collections like `[]` and `{}`.
Almost everything else is "truthy": `bool("no")` → `True` (non-empty text is truthy!).

</details>

---

### 16. Is Python case-sensitive? 🟢

<details>
<summary>👀 Show answer</summary>

Yes. `price`, `Price` and `PRICE` are three different variables.

</details>

---

### 17. What are the rules for naming variables? 🟢

<details>
<summary>👀 Show answer</summary>

- Can contain letters, numbers and `_`
- Cannot start with a number (`2price` ❌)
- Cannot contain spaces or symbols like `-` (`total-price` ❌)
- Cannot be a Python keyword (`class`, `if`, `for`, `True` ❌)
- Convention (PEP 8): `snake_case` for variables

</details>

---

### 18. Does Python have constants? 🟡

<details>
<summary>👀 Show answer</summary>

Not truly. Python has no keyword to lock a value. By **convention**, names in `UPPER_CASE` (like `MAX_RETRIES = 3`) are treated as constants, and developers agree not to change them.

</details>

---

### 19. How do you assign multiple variables in one line? How do you swap two variables? 🟡

<details>
<summary>👀 Show answer</summary>

```python
region, replicas = "ap-south-1", 3     # multiple assignment

a, b = 1, 2
a, b = b, a                            # swap: now a = 2, b = 1
```
No temporary variable needed.

</details>

---

## 🌍 Real-world scenario questions

### 20. A setting `MAX_RETRIES` arrives as `"5"`. Your code does `MAX_RETRIES * 2` and prints `55`. Why? 🟡

<details>
<summary>👀 Show answer</summary>

`"5" * 2` repeats the text → `"55"`. The value is a `str`, not an `int`.
Fix: `max_retries = int(MAX_RETRIES)` before doing math.

</details>

### 21. You send `temperature="0.7"` to an AI model and get an error. What's wrong? 🟡

<details>
<summary>👀 Show answer</summary>

The AI service expects a **float**, but you sent a **string**. Use `temperature=0.7` (no quotes), or convert with `float("0.7")`.

</details>

### 22. How would you build a prompt that includes a log message stored in a variable? 🟢

<details>
<summary>👀 Show answer</summary>

With an f-string:
```python
prompt = f"Explain this error in simple words: {error_message}"
```

</details>

### 23. How would you show a monthly cloud cost like `$1,234.50`? 🟢

<details>
<summary>👀 Show answer</summary>

```python
cost = 1234.5
print(f"Monthly cost: ${cost:,.2f}")   # Monthly cost: $1,234.50
```

</details>
