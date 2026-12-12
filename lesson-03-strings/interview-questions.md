# Lesson 03 — Interview Questions & Answers

🌐 **English** | [हिंदी](interview-questions.hi.md) · ⬅️ [Back to lesson](README.md)

Levels: 🟢 Basic · 🟡 Intermediate · 🔴 Tricky

---

### 1. What is a string in Python? 🟢

<details>
<summary>👀 Show answer</summary>

A string (`str`) is a sequence of characters — text inside single, double or triple quotes:
```python
"hello"   'hello'   """hello"""
```

</details>

---

### 2. What is the difference between single, double and triple quotes? 🟢

<details>
<summary>👀 Show answer</summary>

Single and double quotes are the same. Use one when the text contains the other: `"It's ok"`.
Triple quotes (`"""..."""` or `'''...'''`) allow text across **multiple lines** and are also used for docstrings.

</details>

---

### 3. What does "strings are immutable" mean? 🟡

<details>
<summary>👀 Show answer</summary>

Once created, a string **cannot be changed**. Methods like `upper()` or `replace()` return a **new** string:
```python
s = "hello"
s.upper()      # returns "HELLO", but s is still "hello"
s[0] = "H"     # TypeError
```
To "change" it, store the new string: `s = s.upper()`.

</details>

---

### 4. What is indexing? What does a negative index mean? 🟢

<details>
<summary>👀 Show answer</summary>

Indexing gets one character by its position. Positions start at `0`. Negative indexes count from the end:
```python
s = "PYTHON"
s[0]    # 'P'
s[-1]   # 'N'  (last)
s[-2]   # 'O'
```

</details>

---

### 5. Explain slicing `s[start:end:step]`. 🟢

<details>
<summary>👀 Show answer</summary>

It returns part of a string. `start` is included, `end` is excluded, `step` is how many to jump:
```python
s = "PYTHON"
s[1:4]    # 'YTH'
s[:2]     # 'PY'
s[::2]    # 'PTO'
```

</details>

---

### 6. How do you reverse a string? 🟢

<details>
<summary>👀 Show answer</summary>

```python
"PYTHON"[::-1]    # 'NOHTYP'
```

</details>

---

### 7. What happens if you slice beyond the length? And index beyond it? 🔴

<details>
<summary>👀 Show answer</summary>

- **Slicing** never fails — it just stops at the end: `"abc"[0:100]` → `'abc'`
- **Indexing** fails: `"abc"[100]` → `IndexError: string index out of range`

</details>

---

### 8. What is the difference between `strip()`, `lstrip()` and `rstrip()`? 🟢

<details>
<summary>👀 Show answer</summary>

- `strip()` removes whitespace from **both ends**
- `lstrip()` from the **left** only
- `rstrip()` from the **right** only

They can also remove specific characters: `"--hi--".strip("-")` → `'hi'`.

</details>

---

### 9. What is the difference between `find()` and `index()`? 🟡

<details>
<summary>👀 Show answer</summary>

Both return the position of the first match. If the text is **not found**:
- `find()` returns `-1`
- `index()` raises a `ValueError`

Use `find()` when "not found" is normal, `index()` when it should never happen.

</details>

---

### 10. How do you check if a string contains a word? 🟢

<details>
<summary>👀 Show answer</summary>

Use `in`:
```python
"error" in "disk error"    # True
```
It's case-sensitive, so for a case-insensitive check: `"error" in text.lower()`.

</details>

---

### 11. What does `split()` return? What is the difference between `split()` and `split(" ")`? 🔴

<details>
<summary>👀 Show answer</summary>

`split()` returns a **list** of strings.
- `split()` with no argument splits on **any whitespace** and ignores extra spaces
- `split(" ")` splits on **every single space**, so extra spaces create empty strings

```python
"a  b".split()       # ['a', 'b']
"a  b".split(" ")    # ['a', '', 'b']
```

</details>

---

### 12. What does `join()` do? Why is the syntax `"-".join(items)`? 🟡

<details>
<summary>👀 Show answer</summary>

`join()` glues a list of strings into one string, with the separator between them:
```python
"-".join(["prod", "api", "logs"])    # 'prod-api-logs'
```
`join` is a method of the **separator** string, which is why the separator comes first. All items must be strings — `"-".join(["a", 1])` raises a `TypeError`.

</details>

---

### 13. What is the difference between `upper()`, `title()` and `capitalize()`? 🟢

<details>
<summary>👀 Show answer</summary>

```python
"alex johnson".upper()        # 'ALEX JOHNSON'
"alex johnson".title()        # 'Alex Johnson'
"alex johnson".capitalize()   # 'Alex johnson'
```

</details>

---

### 14. What is an escape character? Name a few. 🟢

<details>
<summary>👀 Show answer</summary>

A backslash `\` followed by a character with special meaning: `\n` (new line), `\t` (tab), `\"` (double quote), `\'` (single quote), `\\` (backslash).

</details>

---

### 15. What is a raw string? When would you use it? 🟡

<details>
<summary>👀 Show answer</summary>

A string with `r` before the quotes, where backslashes are kept as normal characters:
```python
r"C:\new\test"    # backslashes stay as they are
```
Used for **Windows paths** and **regular expressions**, which contain many backslashes.

</details>

---

### 16. How do you check if a string contains only digits? Does `"12.5".isdigit()` return `True`? 🔴

<details>
<summary>👀 Show answer</summary>

Use `isdigit()`. `"12.5".isdigit()` returns **`False`** because `.` is not a digit, and `"-5".isdigit()` is also `False`.
To check a decimal number, try `float(text)` (you'll learn to handle errors with `try`/`except` in a later lesson).

</details>

---

### 17. What is the difference between `+` and f-strings for building text? 🟡

<details>
<summary>👀 Show answer</summary>

`+` only joins strings, so numbers must be converted with `str()`. f-strings convert automatically and are more readable:
```python
"Total: " + str(5)    # works, but harder to read
f"Total: {5}"         # preferred
```
Building a long string with `+` in many steps is also slower — for many pieces, use `"".join(pieces)`.

</details>

---

### 18. How does `*` work with strings? 🟢

<details>
<summary>👀 Show answer</summary>

It repeats the string:
```python
"-" * 10     # '----------'
"ab" * 3     # 'ababab'
```

</details>

---

## 🌍 Real-world scenario questions

### 19. You have an ARN `arn:aws:s3:::my-bucket`. How do you get the bucket name? 🟡

<details>
<summary>👀 Show answer</summary>

```python
arn = "arn:aws:s3:::my-bucket"
arn.split(":")[-1]     # 'my-bucket'
```
`[-1]` takes the last piece, which works even though there are empty pieces in the middle.

</details>

### 20. Your code checks `if "ERROR" in log_line` but misses some errors. Why? 🟡

<details>
<summary>👀 Show answer</summary>

Some lines probably use `"error"` or `"Error"`. `in` is case-sensitive. Normalize first:
```python
"error" in log_line.lower()
```

</details>

### 21. An AI model returns `"  Yes\n"`. Your check `answer == "Yes"` is `False`. How do you fix it? 🟡

<details>
<summary>👀 Show answer</summary>

The answer has extra spaces and a new line. Clean it first:
```python
answer.strip() == "Yes"
```
Even safer: `answer.strip().lower() == "yes"`.

</details>

### 22. How do you turn a user-provided app name like `"  My Cool App "` into a valid cloud resource name? 🟢

<details>
<summary>👀 Show answer</summary>

```python
"  My Cool App ".strip().lower().replace(" ", "-")    # 'my-cool-app'
```

</details>

### 23. How would you show only the last 4 digits of an account ID `"123456789012"`? 🔴

<details>
<summary>👀 Show answer</summary>

```python
account_id = "123456789012"
"*" * (len(account_id) - 4) + account_id[-4:]    # '********9012'
```
This uses repetition, `len()` and slicing — it's how sensitive IDs are hidden in logs and dashboards.

</details>
