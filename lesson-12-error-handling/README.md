# Lesson 12 — Error Handling: Scripts That Don't Crash

🌐 **English** | [हिंदी](README.hi.md)

🎯 **Interview prep:** [Interview questions & answers](interview-questions.md) for this lesson

In the real world, things go wrong all the time: a file is missing, a user types `abc`, the network drops, a cloud API times out, or an AI model returns text that isn't valid JSON. Until now, any of these **crashed** your program. This lesson teaches you to **expect** problems and **handle** them — the difference between a script that works on your laptop and one you can trust in production.

Each topic has its own file. Run them one by one, in order:

| # | Topic | File |
|---|---|---|
| 1 | What are exceptions? | [`01_what_are_exceptions.py`](01_what_are_exceptions.py) |
| 2 | `try` / `except` | [`02_try_except.py`](02_try_except.py) |
| 3 | `else` and `finally` | [`03_else_finally.py`](03_else_finally.py) |
| 4 | Raising your own errors | [`04_raising_errors.py`](04_raising_errors.py) |
| 5 | Retry with backoff | [`05_retry_pattern.py`](05_retry_pattern.py) |
| 6 | Handling file and JSON errors | [`06_safe_file_and_json.py`](06_safe_file_and_json.py) |
| 7 | Real-world example | [`07_real_world_example.py`](07_real_world_example.py) |

**Sample data** in [`sample_data/`](sample_data/): `good_config.json` and `broken_config.json` (a JSON file with a trailing comma).

```powershell
python lesson-12-error-handling\01_what_are_exceptions.py
```

---

## 1. What are exceptions?

▶️ Code: [`01_what_are_exceptions.py`](01_what_are_exceptions.py) · Run: `python lesson-12-error-handling\01_what_are_exceptions.py`

When something goes wrong **while the program runs**, Python **raises an exception**. If nobody handles it, the program stops and prints a **traceback**. You've already met most of them:

| Exception | When it happens | Example |
|---|---|---|
| `ValueError` | right type, wrong value | `int("abc")` |
| `TypeError` | wrong type for the operation | `"5" + 1` |
| `ZeroDivisionError` | dividing by zero | `10 / 0` |
| `IndexError` | list position doesn't exist | `["a"][5]` |
| `KeyError` | dict key doesn't exist | `{"a": 1}["b"]` |
| `FileNotFoundError` | file doesn't exist | `open("missing.txt")` |
| `NameError` | variable was never created | `print(undefined_name)` |
| `TimeoutError`, `ConnectionError` | network problems | calling a slow or unreachable API |

**How to read a traceback** — always start from the **last line**:

```
Traceback (most recent call last):
  File "app.py", line 12, in <module>       ← WHERE: file and line number
    total = price + tax                     ← the line that failed
TypeError: can only concatenate str ...     ← WHAT went wrong — read this first!
```

💡 **Syntax errors** (missing colon, wrong indentation) are different: Python finds them **before** running anything, so `try` / `except` can't catch them. You fix those by correcting the code.

---

## 2. `try` / `except`

▶️ Code: [`02_try_except.py`](02_try_except.py) · Run: `python lesson-12-error-handling\02_try_except.py`

Put risky code in `try`. If an exception happens, Python jumps to the matching `except` **instead of crashing**:

```python
try:
    number = int(text)
    print("Converted:", number)
except ValueError:
    print(f"'{text}' is not a whole number")

print("The program keeps running!")
```

`as error` gives you the exception object, so you can show its message:
```python
except ZeroDivisionError as error:
    print("Problem:", error)        # division by zero
```

**Different problems, different handling** — add one `except` per type:
```python
try:
    return int(config["port"])
except KeyError:
    return 8080              # port missing
except ValueError:
    return 8080              # port isn't a number
```

**Several types handled the same way** — put them in a tuple:
```python
except (ValueError, TypeError):
```

💡 **`try` / `except` vs `isdigit()`:** `float("-3")` and `float("1e3")` work, but `"-3".isdigit()` is `False`. Converting inside `try` and catching `ValueError` is often simpler and more correct than checking first. Python programmers call this *"it's easier to ask forgiveness than permission"*.

### 🌍 Where is this used in real projects?
- **Cloud:** reading settings that may be missing or badly formatted; talking to APIs that may fail
- **GenAI:** converting an AI's answer (`"8"`, `"eight"`, `"8/10"`...) into a number without crashing

---

## 3. `else` and `finally`

▶️ Code: [`03_else_finally.py`](03_else_finally.py) · Run: `python lesson-12-error-handling\03_else_finally.py`

| Block | Runs when |
|---|---|
| `try` | always (first) |
| `except` | only if an exception happened |
| `else` | only if **no** exception happened |
| `finally` | **always**, error or not — for cleanup |

```python
try:
    replicas = int(text)
except ValueError:
    print("not a whole number")
else:
    print(f"OK, {replicas} replicas")
finally:
    print("done checking")
```

`finally` is for things that **must** happen no matter what: closing a connection, releasing a lock, deleting a temporary file.

💡 `with open(...)` from Lesson 10 is a built-in `try` / `finally` — that's how it always closes the file, even when an error happens.

### 🌍 Where is this used in real projects?
- **Cloud:** always close database connections, always remove temporary files, always unlock a resource — even if the deployment step fails

---

## 4. Raising your own errors

▶️ Code: [`04_raising_errors.py`](04_raising_errors.py) · Run: `python lesson-12-error-handling\04_raising_errors.py`

`raise` stops a function and sends an error to whoever called it. Use it when your function receives input it can't work with (this is the `raise` you saw in Lesson 08):

```python
def monthly_cost(price_per_hour, count):
    if price_per_hour < 0:
        raise ValueError(f"price cannot be negative: {price_per_hour}")
    return price_per_hour * count * 730
```

The **caller** decides what to do with it:
```python
try:
    monthly_cost(-0.1, 2)
except ValueError as error:
    print("Rejected:", error)
```

**Your own exception type** makes errors clear and easy to catch separately. It's a tiny class (classes come in Lesson 15 — for now, copy this pattern):
```python
class ConfigError(Exception):
    """Raised when a config is invalid."""

raise ConfigError("missing required key 'env'")
```

**Re-raise** with a plain `raise` inside `except`: handle part of the problem (e.g. log it), then pass the same error on to the caller.

💡 **Why raise instead of `print`?** A function that prints an error and returns `None` hides the problem — the caller might continue with bad data. Raising forces the caller to deal with it.

### 🌍 Where is this used in real projects?
- **Cloud:** stop a deployment immediately if the config is invalid, with a clear message saying exactly what's wrong
- **GenAI:** raise `InvalidAnswerError` when the AI's answer is missing fields, so the caller can retry or fall back

---

## 5. Retry with backoff

▶️ Code: [`05_retry_pattern.py`](05_retry_pattern.py) · Run: `python lesson-12-error-handling\05_retry_pattern.py`

Calls to cloud services and AI models sometimes fail for a moment — a timeout, a dropped connection, or "too many requests". The standard fix: **wait a little and try again**, waiting **longer** each time (**exponential backoff**):

```python
import time

delay = 0.1
for attempt in range(1, MAX_ATTEMPTS + 1):
    try:
        answer = flaky_api_call()
        break                                   # success: stop retrying
    except (TimeoutError, ConnectionError) as error:
        print(f"Attempt {attempt} failed, waiting {delay:.1f}s")
        time.sleep(delay)                       # pause the program
        delay *= 2                              # 0.1 → 0.2 → 0.4 ...
else:
    print("All attempts failed")
```

```
Attempt 1: TimeoutError (timed out), waiting 0.1s
Attempt 2: ConnectionError (connection reset), waiting 0.2s
Attempt 3: success -> OK: 3 buckets
```

💡 `import time` loads Python's built-in time tools; `time.sleep(seconds)` pauses the program. The fake `flaky_api_call()` is planned to fail twice and then work, so you see the same output every time.

⚠️ **Only retry errors that can fix themselves** (timeouts, network problems, rate limits). Never retry a wrong password or invalid input — it will fail every time.

### 🌍 Where is this used in real projects?
- **Cloud:** AWS and Google Cloud both recommend retries with exponential backoff; their SDKs (boto3, google-cloud) do it automatically for many calls
- **GenAI:** AI APIs return "rate limit" errors when you send too many requests — retrying with backoff is the standard fix

---

## 6. Handling file and JSON errors

▶️ Code: [`06_safe_file_and_json.py`](06_safe_file_and_json.py) · Run: `python lesson-12-error-handling\06_safe_file_and_json.py`

Now you can fix the problems from Lessons 10 and 11:

```python
def load_config(path):
    try:
        with open(path, encoding="utf-8") as f:
            return DEFAULTS | json.load(f)
    except FileNotFoundError:
        print(f"{path.name}: not found, using defaults")
    except json.JSONDecodeError as error:
        print(f"{path.name}: invalid JSON at line {error.lineno}, column {error.colno}")
    return DEFAULTS.copy()
```

```
broken_config.json: invalid JSON at line 3, column 25 (Illegal trailing comma before end of object)
```

`json.JSONDecodeError` tells you **exactly where** the problem is (`error.lineno`, `error.colno`, `error.msg`) — very helpful when a config file is broken.

The same pattern handles an AI that answers in plain text instead of JSON:
```python
try:
    data = json.loads(ai_text)
except json.JSONDecodeError:
    print("Not JSON, asking the AI again")
```

### 🌍 Where is this used in real projects?
- **Cloud:** a script that starts with safe defaults if its config file is missing, and explains clearly if the file is broken
- **GenAI:** handle the (common) case where the AI's "JSON" answer isn't valid JSON

---

## 7. Real-world example: a robust batch of AI calls

▶️ Code: [`07_real_world_example.py`](07_real_world_example.py) · Run: `python lesson-12-error-handling\07_real_world_example.py`

The script sends 5 questions to a **fake AI service** that's planned to fail in different ways — exactly the problems real AI apps face:

| Question | What the fake AI does | How the script handles it |
|---|---|---|
| CPU high | times out once, then answers | retries and succeeds |
| Disk full | answers correctly | OK |
| Login failed | answers in plain text, not JSON | `InvalidAnswerError` → logged |
| Latency high | JSON missing the `"fix"` key | `InvalidAnswerError` → logged |
| Pod down | connection fails every time | gives up after 3 tries → logged |

```
Q: Why is CPU high?
    retry 1 after TimeoutError
    OK -> traffic spike / add replicas
Q: Why is the disk full?
    OK -> old logs / rotate logs
Q: Why did login fail?
    FAILED (not JSON: 'I think it might be the database...')
Q: Why is latency high?
    FAILED (missing keys: ['fix'])
Q: Why is the pod down?
    retry 1 after ConnectionError
    retry 2 after ConnectionError
    FAILED (network)

Succeeded: 2 | Failed: 3 (details in ai_errors.jsonl)
```

**The key design ideas:**
1. **Retry** only network errors (`ask_with_retry`)
2. **Validate** the answer and raise a clear custom error (`parse_answer`)
3. **One failure never stops the batch** — each question has its own `try`, and failures are saved to a JSON Lines file to look at later

💡 You don't need to understand `fake_ai_call()` — it only plays back the planned results. In Lesson 22, a real Amazon Bedrock call takes its place, and the rest of the code stays the same.

---

## ⚠️ Common mistakes

### 1. Catching the wrong exception type
```python
❌ try:
    int("abc")
except IndexError:
    print("caught")
```
```
ValueError: invalid literal for int() with base 10: 'abc'
```
✅ Catch the type that actually happens. Run the code once without `try` and read the last line of the traceback to find it.

### 2. A bare `except:` 🔴 (no error, hides real problems!)
```python
❌ try:
    deploy()
except:
    print("something went wrong")
```
```python
✅ except (TimeoutError, ConnectionError) as error:
    print(f"Network problem: {error}")
```
A bare `except:` catches **everything** — typos (`NameError`), bugs, even pressing **Ctrl + C**. You'll never know what really went wrong. Always name the exception types you expect.

### 3. `except: pass` — swallowing errors 🔴 (no error, silent failure!)
```python
❌ try:
    total = int("abc")
except ValueError:
    pass
print(total)
```
```
NameError: name 'total' is not defined
```
`pass` hides the problem, and it explodes later, far from the real cause. At least **print or log** the error, or set a sensible default in the `except` block.

### 4. A general `except` before a specific one 🔴 (no error, wrong handler!)
```python
❌ try:
    int("abc")
except Exception:
    print("general")       # this always runs first...
except ValueError:
    print("specific")      # ...so this is never reached
```
✅ Put **specific** exceptions first, general ones last.

### 5. `try` without `except` or `finally`
```python
❌ try:
    x = 1
print("hi")
```
```
SyntaxError: expected 'except' or 'finally' block
```

### 6. Raising a string
```python
❌ raise "something went wrong"
```
```
TypeError: exceptions must derive from BaseException
```
```python
✅ raise ValueError("something went wrong")
```

### 7. A huge `try` block 🔴 (no error, confusing behaviour!)
```python
❌ try:
    config = load_config()
    servers = get_servers(config)
    report = build_report(servers)
    send_email(report)
except KeyError:
    print("missing key")       # which of the 4 lines failed?
```
✅ Keep `try` blocks **small** — wrap only the line(s) that can raise the error you're handling.

### 8. Retrying errors that can never succeed 🔴 (no error, wasted time and money!)
✅ Retry `TimeoutError`, `ConnectionError` and rate-limit errors. Don't retry `ValueError`, wrong credentials or "not found" — they'll fail every time, and with AI APIs each attempt may cost money.

---

## Quick recap

| Concept | Example |
|---|---|
| Catch an error | `try: ... except ValueError: ...` |
| Get the message | `except ValueError as error: print(error)` |
| Several types | `except (TimeoutError, ConnectionError):` |
| No error happened | `else:` |
| Always run (cleanup) | `finally:` |
| Raise an error | `raise ValueError("clear message")` |
| Your own type | `class ConfigError(Exception): ...` |
| Re-raise | `except ...: log(); raise` |
| Wait | `import time` → `time.sleep(0.5)` |
| Retry with backoff | loop + `try` + `time.sleep(delay)` + `delay *= 2` |
| Broken JSON | `except json.JSONDecodeError as e: e.lineno` |
| Missing file | `except FileNotFoundError:` |

---

## 🏋️ Exercises

Create each file inside the `lesson-12-error-handling` folder and run it. Try first, then check the solution.

### Exercise 1 — Safe divide 🟢 Easy
Create `ex1_safe_divide.py` with `safe_divide(a, b)` that returns `a / b`, or prints a message and returns `None` for `ZeroDivisionError` and `TypeError`. Test it:
```
safe_divide(10, 4) = 2.5
  cannot divide 5 by zero
safe_divide(5, 0) = None
  cannot divide '10' by 2
safe_divide('10', 2) = None
safe_divide(7.5, 2.5) = 3.0
```
✅ Solution: [`solutions/ex1_safe_divide.py`](solutions/ex1_safe_divide.py)

### Exercise 2 — Parse numbers with `try` / `except` 🟢 Easy
Create `ex2_parse_numbers.py` with `values = ["12.5", "-3", "1e3", "abc", "", "0.75", " 42 "]`. Convert each with `float()`, collect the numbers and the rejected values, and compare with what `isdigit()` would accept:
```
Numbers  : [12.5, -3.0, 1000.0, 0.75, 42.0]
Rejected : ['abc', '']
Total    : 1052.25
isdigit() would only accept: []
```
💡 Notice that `float(" 42 ")` works — it ignores the spaces — but `" 42 ".isdigit()` is `False`.

✅ Solution: [`solutions/ex2_parse_numbers.py`](solutions/ex2_parse_numbers.py)

### Exercise 3 — Config loader with clear errors 🟡 Medium
Create `ex3_config_loader.py`. Write a `ConfigError` exception and `load_config(path)` that raises `ConfigError` with a clear message when the file is missing, the JSON is invalid, or a required key (`app`, `region`, `replicas`) is missing. Test it on `good_config.json`, `missing.json` and `broken_config.json` from `sample_data/`:
```
OK     good_config.json: payments-api x3 in ap-south-1
ERROR  missing.json: file not found
ERROR  broken_config.json: invalid JSON on line 3
```
✅ Solution: [`solutions/ex3_config_loader.py`](solutions/ex3_config_loader.py)

### Exercise 4 — A reusable retry function 🟡 Medium
Create `ex4_retry_with_backoff.py` with `retry(func, attempts=4, base_delay=0.05)` that calls `func()`, and on `TimeoutError` or `ConnectionError` waits and tries again, doubling the delay. After the last attempt it should **re-raise** the error. Test it with a fake service that fails twice and one that always fails:
```
Service A (fails 2 times):
  attempt 1 failed (TimeoutError), retrying in 0.05s
  attempt 2 failed (TimeoutError), retrying in 0.10s
  result: deployed
Service B (fails 10 times):
  attempt 1 failed (TimeoutError), retrying in 0.05s
  attempt 2 failed (TimeoutError), retrying in 0.10s
  attempt 3 failed (TimeoutError), retrying in 0.20s
  gave up after 4 attempts
```
💡 The solution has a helper `make_flaky()` that builds fake services. You don't need to understand how it works inside — just use it to test your `retry()`.

✅ Solution: [`solutions/ex4_retry_with_backoff.py`](solutions/ex4_retry_with_backoff.py)

### Exercise 5 — Validate a batch of AI answers 🔴 Hard
Create `ex5_batch_ai_processor.py`. An AI was asked to classify support tickets as JSON with the keys `ticket`, `category` and `priority` (`low`, `medium` or `high`). Write `validate(raw)` that raises a custom `AnswerError` when an answer is not JSON, not a JSON object, missing keys, or has an invalid priority. Process all answers **without crashing**, save the rejected ones to `output/rejected_answers.jsonl`, and print:
```python
ai_answers = [
    '{"ticket": 101, "category": "billing", "priority": "high"}',
    '{"ticket": 102, "category": "login"}',
    'Sure! Here is the JSON you wanted',
    '{"ticket": 103, "category": "network", "priority": "urgent"}',
    '["not", "an", "object"]',
    '{"ticket": 104, "category": "storage", "priority": "low"}',
]
```
```
Valid   : 2 -> tickets [101, 104]
Rejected: 4
  #2: missing ['priority']
  #3: not valid JSON
  #4: bad priority 'urgent'
  #5: JSON is not an object
```
💡 `isinstance(data, dict)` checks that the parsed JSON is an object (a dict), not a list.

✅ Solution: [`solutions/ex5_batch_ai_processor.py`](solutions/ex5_batch_ai_processor.py)

---

➡️ **Next:** Lesson 13 — Modules, `pip` and virtual environments: using libraries like boto3
