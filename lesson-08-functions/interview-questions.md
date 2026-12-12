# Lesson 08 — Interview Questions & Answers

🌐 **English** | [हिंदी](interview-questions.hi.md) · ⬅️ [Back to lesson](README.md)

Levels: 🟢 Basic · 🟡 Intermediate · 🔴 Tricky

---

### 1. What is a function? Why use functions? 🟢

<details>
<summary>👀 Show answer</summary>

A function is a named, reusable block of code defined with `def`. Benefits:
- **Reuse** — write once, call many times
- **Maintainability** — fix a bug in one place
- **Readability** — a good name explains what the code does
- **Testing** — small functions are easy to test on their own

</details>

---

### 2. What is the difference between a parameter and an argument? 🟢

<details>
<summary>👀 Show answer</summary>

- A **parameter** is the name in the function definition: `def greet(name):`
- An **argument** is the actual value passed when calling: `greet("Asha")`

</details>

---

### 3. What is the difference between `print` and `return`? 🟢

<details>
<summary>👀 Show answer</summary>

`print` shows something on the screen and gives back nothing (`None`). `return` sends a value back to the caller so it can be stored and used. A function that only prints can't be used in calculations.

</details>

---

### 4. What does a function return if it has no `return` statement? 🟢

<details>
<summary>👀 Show answer</summary>

`None`.

</details>

---

### 5. Can a function return more than one value? 🟢

<details>
<summary>👀 Show answer</summary>

Yes — Python returns them as a **tuple**, which you can unpack:
```python
def min_max(v):
    return min(v), max(v)

low, high = min_max([3, 9, 1])
```

</details>

---

### 6. What are default arguments? 🟢

<details>
<summary>👀 Show answer</summary>

Parameters with a value used when the caller doesn't pass one: `def f(count=1):`. Parameters with defaults must come after those without.

</details>

---

### 7. What are keyword arguments? 🟢

<details>
<summary>👀 Show answer</summary>

Arguments passed by name: `f(count=3, name="web")`. The order doesn't matter, and calls become easier to read.

</details>

---

### 8. What is the mutable default argument problem? 🔴

<details>
<summary>👀 Show answer</summary>

A default value is created **once**, when the function is defined — not each time it's called. A mutable default like `[]` is shared across calls:
```python
def add(item, items=[]):
    items.append(item)
    return items

add("a")    # ['a']
add("b")    # ['a', 'b']  ← surprise!
```
Fix: use `None` and create the list inside:
```python
def add(item, items=None):
    items = items or []
```

</details>

---

### 9. What is scope? What is the LEGB rule? 🟡

<details>
<summary>👀 Show answer</summary>

Scope is where a variable can be seen. Python looks up names in this order — **LEGB**:
1. **L**ocal — inside the current function
2. **E**nclosing — inside an outer function (for nested functions)
3. **G**lobal — the top level of the file
4. **B**uilt-in — names like `print`, `len`

</details>

---

### 10. Why does this code raise `UnboundLocalError`? 🔴

<details>
<summary>👀 Show answer</summary>

```python
count = 0
def inc():
    count = count + 1
```
Because `count` is assigned inside the function, Python treats it as **local** for the whole function. Then `count + 1` tries to read the local `count` before it has a value. Fix: pass it as a parameter and return the new value (or, rarely, use `global count`).

</details>

---

### 11. What is the `global` keyword? Should you use it? 🟡

<details>
<summary>👀 Show answer</summary>

`global x` inside a function lets you change a global variable. It works, but it's usually avoided because any function can then change shared state, which makes bugs hard to track. Prefer parameters and `return`.

</details>

---

### 12. What are `*args` and `**kwargs`? 🟡

<details>
<summary>👀 Show answer</summary>

- `*args` collects extra **positional** arguments into a **tuple**
- `**kwargs` collects extra **keyword** arguments into a **dict**

```python
def f(*args, **kwargs):
    print(args, kwargs)

f(1, 2, env="prod")    # (1, 2) {'env': 'prod'}
```

</details>

---

### 13. What do `*` and `**` do when calling a function? 🟡

<details>
<summary>👀 Show answer</summary>

They **unpack**:
```python
f(*[1, 2])              # same as f(1, 2)
f(**{"a": 1, "b": 2})   # same as f(a=1, b=2)
```

</details>

---

### 14. What is a lambda function? When would you use it? 🟢

<details>
<summary>👀 Show answer</summary>

A small anonymous function written in one expression: `lambda x: x * 2`. Mostly used as a short `key=` for `sorted()`, `max()` or `min()`:
```python
sorted(items, key=lambda item: item["score"])
```
For anything longer, use `def`.

</details>

---

### 15. What are type hints? Does Python enforce them? 🟡

<details>
<summary>👀 Show answer</summary>

Annotations that describe expected types: `def f(x: int) -> str:`. Python does **not** enforce them at runtime — `f("hello")` still runs. They help readers, editors (auto-complete, warnings) and tools like `mypy` find bugs before running the code.

</details>

---

### 16. What is a docstring? 🟢

<details>
<summary>👀 Show answer</summary>

A string in triple quotes right under the `def` line that describes what the function does. `help(func)` and editors display it.

</details>

---

### 17. Are functions "first-class objects" in Python? What does that mean? 🔴

<details>
<summary>👀 Show answer</summary>

Yes. Functions are values like any other: you can store them in variables, put them in lists or dicts, pass them as arguments, and return them from other functions:
```python
actions = {"start": start_server, "stop": stop_server}
actions["start"]("web-1")
```

</details>

---

### 18. What does "pure function" mean? 🔴

<details>
<summary>👀 Show answer</summary>

A function that (1) always returns the same output for the same input and (2) doesn't change anything outside itself (no globals, no printing, no files). Pure functions are the easiest to test and reuse. `monthly_cost(price, hours)` is pure; a function that sends an alert is not.

</details>

---

## 🌍 Real-world scenario questions

### 19. You copy-pasted the same cost formula in 5 places and found a bug. What should you have done? 🟢

<details>
<summary>👀 Show answer</summary>

Put the formula in one function, e.g. `monthly_cost(price, count=1)`, and call it from all 5 places. Then the fix happens once.

</details>

### 20. How would you design a function to call an AI model so callers can pass any extra settings? 🟡

<details>
<summary>👀 Show answer</summary>

Use fixed parameters for what's required and `**kwargs` for the rest:
```python
def ask_ai(question: str, model: str = "small-model", **options) -> str:
    request = {"model": model, "messages": [{"role": "user", "content": question}], **options}
    ...
```

</details>

### 21. Your function builds the chat history with `def chat(msg, history=[])` and users see each other's messages. Why? 🔴

<details>
<summary>👀 Show answer</summary>

The default list is shared across every call (the mutable default problem), so all users append to the same list. Use `history=None` and create a new list inside the function.

</details>

### 22. Should a validation function print errors or return them? 🟡

<details>
<summary>👀 Show answer</summary>

**Return** them (e.g. a list of error messages, or `True`/`False`). The caller then decides what to do — print, log, stop a deployment, or send an alert. Returning keeps the function reusable and easy to test.

</details>
