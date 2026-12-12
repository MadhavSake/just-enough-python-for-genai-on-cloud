# Lesson 12 — Interview Questions & Answers

🌐 **English** | [हिंदी](interview-questions.hi.md) · ⬅️ [Back to lesson](README.md)

Levels: 🟢 Basic · 🟡 Intermediate · 🔴 Tricky

---

### 1. What is an exception? 🟢

<details>
<summary>👀 Show answer</summary>

An event that happens **while a program runs** and stops normal execution — like dividing by zero or opening a missing file. If it isn't handled, the program stops and prints a traceback.

</details>

---

### 2. What is the difference between a syntax error and an exception? 🟢

<details>
<summary>👀 Show answer</summary>

- A **syntax error** is found **before** the program runs (missing colon, bad indentation). Nothing runs until you fix the code. `try`/`except` can't catch it.
- An **exception** happens **during** execution (`ValueError`, `KeyError`...) and can be handled with `try`/`except`.

</details>

---

### 3. How does `try` / `except` / `else` / `finally` work? 🟢

<details>
<summary>👀 Show answer</summary>

- `try` — code that might fail
- `except` — runs only if a matching exception happens
- `else` — runs only if **no** exception happened
- `finally` — runs **always**, for cleanup

</details>

---

### 4. Why is a bare `except:` considered bad practice? 🟡

<details>
<summary>👀 Show answer</summary>

It catches **every** exception — including programming bugs (`NameError`, `TypeError`), `KeyboardInterrupt` (Ctrl + C) and `SystemExit`. Real problems get hidden and are very hard to debug. Catch specific exceptions instead; if you truly need a catch-all, use `except Exception as e:` and **log** it.

</details>

---

### 5. What is the difference between `except Exception` and a bare `except`? 🔴

<details>
<summary>👀 Show answer</summary>

`except Exception` catches normal errors but **not** `KeyboardInterrupt`, `SystemExit` or `GeneratorExit` (they inherit from `BaseException`, not `Exception`). A bare `except:` catches all of them, so even Ctrl + C can't stop the program.

</details>

---

### 6. Does the order of `except` blocks matter? 🟡

<details>
<summary>👀 Show answer</summary>

Yes. Python uses the **first** matching block. Since `ValueError` is a kind of `Exception`, putting `except Exception` first means `except ValueError` is never reached. Always order from **most specific to most general**.

</details>

---

### 7. How do you raise an exception? 🟢

<details>
<summary>👀 Show answer</summary>

```python
raise ValueError("price cannot be negative")
```
You must raise an exception **object** (or class), not a plain string.

</details>

---

### 8. How do you create a custom exception? Why would you? 🟡

<details>
<summary>👀 Show answer</summary>

```python
class ConfigError(Exception):
    """Raised when a config is invalid."""
```
Custom exceptions make errors **meaningful** (`ConfigError` says more than `ValueError`) and let callers catch **your** errors separately from Python's built-in ones.

</details>

---

### 9. What does a plain `raise` inside an `except` block do? 🟡

<details>
<summary>👀 Show answer</summary>

It **re-raises** the same exception, keeping its original traceback. Useful when you want to log or clean up, but still let the caller know something failed.

</details>

---

### 10. What is exception chaining (`raise ... from ...`)? 🔴

<details>
<summary>👀 Show answer</summary>

When you raise a new exception inside `except`, Python shows both — *"During handling of the above exception, another exception occurred"*. Use `from` to make the link explicit, or `from None` to hide the original:
```python
except json.JSONDecodeError as error:
    raise ConfigError("invalid config file") from error
```

</details>

---

### 11. What is "EAFP" vs "LBYL"? 🔴

<details>
<summary>👀 Show answer</summary>

- **LBYL** — *Look Before You Leap*: check first (`if text.isdigit(): int(text)`)
- **EAFP** — *Easier to Ask Forgiveness than Permission*: just try, and handle the exception (`try: int(text) except ValueError: ...`)

Python style usually prefers **EAFP**: it's often shorter, handles more cases (`"-3"`, `"1e3"`), and avoids race conditions (e.g. a file deleted between the `exists()` check and `open()`).

</details>

---

### 12. When should you use `finally`? 🟢

<details>
<summary>👀 Show answer</summary>

For cleanup that must **always** happen: closing connections, releasing locks, deleting temporary files. (`with` statements do this automatically for files and many other resources.)

</details>

---

### 13. What is exponential backoff? 🟡

<details>
<summary>👀 Show answer</summary>

A retry strategy where the wait time **doubles** after each failure (1 s, 2 s, 4 s...). It gives an overloaded or flaky service time to recover, instead of hammering it. Often a little **random "jitter"** is added so many clients don't retry at exactly the same moment.

</details>

---

### 14. Which errors should you retry, and which not? 🟡

<details>
<summary>👀 Show answer</summary>

- **Retry:** temporary problems — timeouts, connection errors, rate limits (HTTP 429), "service unavailable" (HTTP 503)
- **Don't retry:** permanent problems — invalid input (`ValueError`), wrong credentials (HTTP 401/403), "not found" (HTTP 404)

</details>

---

### 15. What's wrong with `except ValueError: pass`? 🟡

<details>
<summary>👀 Show answer</summary>

It **swallows** the error silently. The program continues as if nothing happened, often with missing or wrong data, and the failure shows up later somewhere else. At minimum, log the error or set a sensible default.

</details>

---

### 16. How do you find out which exception type to catch? 🟢

<details>
<summary>👀 Show answer</summary>

Run the code without `try` and read the **last line of the traceback** — it names the exception type, e.g. `ValueError: invalid literal for int()...`.

</details>

---

## 🌍 Real-world scenario questions

### 17. Your script calls a cloud API that sometimes times out. How do you make it reliable? 🟡

<details>
<summary>👀 Show answer</summary>

Wrap the call in a retry loop with exponential backoff, catching only **temporary** errors (`TimeoutError`, `ConnectionError`, rate limits), with a **maximum** number of attempts. After the last attempt, re-raise or report a clear failure. (Many SDKs, like boto3, already retry some calls for you — check before adding your own.)

</details>

### 18. You process 1,000 AI requests in a loop and one bad answer crashes everything. How do you fix it? 🟡

<details>
<summary>👀 Show answer</summary>

Put a `try`/`except` **inside** the loop around each item, catch the specific errors (network, invalid JSON, missing keys), record the failure (e.g. to a JSON Lines file) and **continue** with the next item. Report a summary at the end.

</details>

### 19. The AI is asked for JSON but sometimes returns plain text. How do you handle it? 🟡

<details>
<summary>👀 Show answer</summary>

```python
try:
    data = json.loads(answer)
except json.JSONDecodeError:
    # retry with a stricter prompt, or fall back, or log and skip
```
Then validate the keys and values before using the data.

</details>

### 20. Should a library function print an error message or raise an exception? 🔴

<details>
<summary>👀 Show answer</summary>

**Raise.** The function doesn't know how it's being used — in a CLI, a web API or a scheduled job. Raising lets the **caller** decide whether to show a message, retry, log, or stop. Printing hides the failure from the code that called it.

</details>

### 21. A config file is missing in production. Should the app crash or use defaults? 🔴

<details>
<summary>👀 Show answer</summary>

It depends on the setting:
- **Optional** settings (log level, page size) → use safe defaults and log a warning
- **Required** settings (database host, API key) → **fail fast** with a clear error message at startup

Starting with a wrong database address or no credentials causes much more confusing failures later.

</details>
