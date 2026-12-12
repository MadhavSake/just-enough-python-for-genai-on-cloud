# Lesson 08 — Functions: Writing Reusable Code

🌐 **English** | [हिंदी](README.hi.md)

🎯 **Interview prep:** [Interview questions & answers](interview-questions.md) for this lesson

You've been **using** functions since Lesson 01: `print()`, `len()`, `sorted()`. Now you'll **write your own**. A function gives a name to a piece of logic — like `monthly_cost()` or `build_messages()` — so you can reuse it anywhere, fix it in one place, and keep your code easy to read. Every real cloud script and AI app is built from small functions.

Each topic has its own file. Run them one by one, in order:

| # | Topic | File |
|---|---|---|
| 1 | Defining and calling functions | [`01_defining_functions.py`](01_defining_functions.py) |
| 2 | Parameters and `return` | [`02_parameters_return.py`](02_parameters_return.py) |
| 3 | Default values and keyword arguments | [`03_default_keyword_args.py`](03_default_keyword_args.py) |
| 4 | Scope: local and global variables | [`04_scope.py`](04_scope.py) |
| 5 | `*args` and `**kwargs` | [`05_args_kwargs.py`](05_args_kwargs.py) |
| 6 | Type hints, functions as values, `lambda` | [`06_more_function_tools.py`](06_more_function_tools.py) |
| 7 | Real-world example | [`07_real_world_example.py`](07_real_world_example.py) |

```powershell
python lesson-08-functions\01_defining_functions.py
```
After running each file, read its section below and match the output with the code.

---

## 1. Defining and calling functions

▶️ Code: [`01_defining_functions.py`](01_defining_functions.py) · Run: `python lesson-08-functions\01_defining_functions.py`

Use `def` ("define"), a name, brackets, and a colon. The body is indented:

```python
def show_banner():
    """Print a banner."""            # docstring: describes the function
    print("=" * 30)
    print("   Cloud Health Report")
    print("=" * 30)
```

**Defining a function does not run it.** You must **call** it, with brackets:

```python
show_banner()
show_banner()     # reuse it as many times as you like
```

The line in triple quotes right under `def` is a **docstring**. It explains what the function does, and `help(show_banner)` shows it.

**Why use functions?**
1. **Write once, use many times** — no copy-paste
2. **Fix a bug in one place** — every caller gets the fix
3. **Give logic a name** — `monthly_cost(...)` is easier to read than the formula

💡 Function names follow the same rules as variable names: `snake_case`, and usually a **verb**: `get_cost`, `check_health`, `build_prompt`.

### 🌍 Where is this used in real projects?
- **Cloud:** `check_server()`, `create_bucket()`, `send_alert()` — each task gets its own function
- **GenAI:** `build_prompt()`, `call_model()`, `clean_answer()` — an AI app is a chain of small functions

---

## 2. Parameters and `return`

▶️ Code: [`02_parameters_return.py`](02_parameters_return.py) · Run: `python lesson-08-functions\02_parameters_return.py`

**Parameters** are the inputs a function accepts. The values you pass in are called **arguments**:

```python
def greet(name):            # name is a parameter
    print(f"Hello, {name}!")

greet("Asha")               # "Asha" is an argument
```

**`return`** sends a value **back** to the caller, so you can store and use it:

```python
def monthly_cost(cost_per_hour, hours):
    return cost_per_hour * hours

web_cost = monthly_cost(0.05, 730)     # 36.5
```

**`print` vs `return`** — the most important difference in this lesson:

| | `print` | `return` |
|---|---|---|
| Shows text on screen | ✅ | ❌ |
| Gives a value back | ❌ (gives `None`) | ✅ |
| Can you use the result in math or other code? | ❌ | ✅ |

```python
x = add_print(2, 3)     # prints 5, but x is None
y = add_return(2, 3)    # prints nothing, but y is 5
```

`return` also **ends** the function immediately — handy for checks:

```python
def status(cpu):
    if cpu > 90:
        return "CRITICAL"
    if cpu > 75:
        return "WARNING"
    return "OK"
```

**Return several values** — Python packs them into a tuple, and you unpack it:

```python
def min_max(values):
    return min(values), max(values)

low, high = min_max([45, 93, 78])
```

💡 A function with no `return` gives back `None`.

### 🌍 Where is this used in real projects?
- **Cloud:** `cost = monthly_cost(price, hours)`, then add it to a total; `status = health_status(cpu)`, then decide whether to alert
- **GenAI:** `answer = call_model(prompt)`, then clean it, check it and show it — none of that works if the function only `print`s

---

## 3. Default values and keyword arguments

▶️ Code: [`03_default_keyword_args.py`](03_default_keyword_args.py) · Run: `python lesson-08-functions\03_default_keyword_args.py`

A **default value** is used when the caller doesn't pass that argument:

```python
def monthly_cost(cost_per_hour, count=1, hours=730):
    return cost_per_hour * count * hours

monthly_cost(0.05)            # count=1, hours=730 → 36.50
monthly_cost(0.05, 3)         # count=3           → 109.50
```

**Keyword arguments** name the parameter, so the order doesn't matter and you can skip some:

```python
monthly_cost(0.05, hours=100)                       # skip count
monthly_cost(hours=100, cost_per_hour=0.05, count=2)
```

They also make calls much easier to read:

```python
create_server("web-1", "small", True)                    # what is True?
create_server(name="web-1", size="small", public=True)   # clear!
```

⚠️ **Rule:** parameters **with** defaults must come **after** parameters without defaults: `def f(a, b=1):` ✅ — `def f(a=1, b):` ❌

### 🌍 Where is this used in real projects?
- **Cloud:** `create_server(name, size="small", region="ap-south-1")` — sensible defaults, override only what you need
- **GenAI:** AI SDKs use this everywhere: `ask(question, model="small-model", temperature=0.7, max_tokens=500)`

---

## 4. Scope: local and global variables

▶️ Code: [`04_scope.py`](04_scope.py) · Run: `python lesson-08-functions\04_scope.py`

**Scope** is where a variable exists.

| | Created... | Exists... |
|---|---|---|
| **Local** variable | inside a function | only inside that function |
| **Global** variable | at the top level of the file | everywhere in the file |

```python
def calculate():
    result = 42          # local
    return result

print(result)            # NameError — result only lives inside calculate()
```

Functions can **read** global variables (great for constants):

```python
TAX_RATE = 0.18
def add_tax(amount):
    return amount * (1 + TAX_RATE)
```

The same name inside and outside a function gives **two different variables** — the global one is not changed.

✅ **Best practice:** pass values **in** as parameters and get results **out** with `return`. Don't change global variables from inside functions — it makes bugs very hard to find.

### 🌍 Where is this used in real projects?
- **Cloud:** keep fixed settings like `HOURS_PER_MONTH` or `VALID_ENVS` as global constants that every function can read
- **GenAI:** each call to `build_messages()` creates its **own** local list, so one user's conversation can't leak into another's

---

## 5. `*args` and `**kwargs`

▶️ Code: [`05_args_kwargs.py`](05_args_kwargs.py) · Run: `python lesson-08-functions\05_args_kwargs.py`

| Syntax | Collects | Into a |
|---|---|---|
| `*args` | any number of **positional** arguments | tuple |
| `**kwargs` | any number of **keyword** arguments | dict |

```python
def total_cost(*costs):
    return sum(costs)

total_cost(10, 20)          # 30
total_cost(5, 5, 5, 5)      # 20

def make_tags(**tags):
    return ", ".join(f"{k}={v}" for k, v in tags.items())

make_tags(env="prod", owner="team-a")    # 'env=prod, owner=team-a'
```

Very common for AI calls — fixed parameters plus "any extra settings":

```python
def ask_ai(question, model="small-model", **options):
    settings = {"model": model, **options}
    ...

ask_ai("Explain RAG", model="large-model", temperature=0.2, max_tokens=300)
```

The other direction — `*` and `**` **unpack** a list or dict into arguments:

```python
connect(*["db.internal", 5432])                         # connect("db.internal", 5432)
connect(**{"host": "cache.internal", "port": 6379})     # connect(host=..., port=...)
```

💡 The names `args` and `kwargs` are just a habit. The `*` and `**` are what matter.

### 🌍 Where is this used in real projects?
- **Cloud:** pass a settings dict straight into a function: `create_server(**config)`
- **GenAI:** forward any extra AI settings (`temperature`, `max_tokens`, `top_p`...) without listing every one in your function

---

## 6. Type hints, functions as values, `lambda`

▶️ Code: [`06_more_function_tools.py`](06_more_function_tools.py) · Run: `python lesson-08-functions\06_more_function_tools.py`

**Type hints** say what types go in and come out:

```python
def monthly_cost(cost_per_hour: float, count: int = 1) -> float:
    return cost_per_hour * count * 730

def find_server(name: str, servers: list[str]) -> bool:
    return name in servers
```

They don't change how the code runs, but they document your code and let VS Code warn you about mistakes. `list | None` means "a list **or** `None`".

**Functions are values** — you can pass a function into another function. You already did this with `key=`:

```python
sorted(servers, key=len)              # use len() to compare items
max(costs, key=costs.get)             # Lesson 07
```

**`lambda`** is a tiny one-line function without a name: `lambda inputs: result`

```python
double = lambda x: x * 2
sorted(costs, key=lambda item: item[1], reverse=True)    # sort pairs by the second value
```

Use `lambda` only for short, simple logic — mostly with `key=`.

### 🌍 Where is this used in real projects?
- **Cloud & GenAI:** professional Python code uses type hints almost everywhere; AI SDKs are fully type-hinted, so your editor can show you the right parameters
- **GenAI:** `sorted(results, key=lambda r: r["score"], reverse=True)` — rank search results by score

---

## 7. Real-world example: everything together

▶️ Code: [`07_real_world_example.py`](07_real_world_example.py) · Run: `python lesson-08-functions\07_real_world_example.py`

Five small, reusable helpers — the way real projects are organised:

| Function | What it does | Uses |
|---|---|---|
| `monthly_cost(price, count=1)` | cost for N servers | default value, `return` |
| `health_status(cpu, warn=75, critical=90)` | OK / WARNING / CRITICAL | early `return` |
| `resource_name(env, app, kind)` | clean, valid resource name | validation |
| `build_messages(system, question, history=None)` | AI chat message list | optional parameter, list of dicts |
| `estimate_tokens(text)` | rough token count (~4 characters per token) | `return` |

Output:
```
web-1  $  36.50  OK
web-2  $  36.50  CRITICAL
db-1   $ 146.00  WARNING
Total monthly cost: $219.00
Same with 3x servers: $109.50

prod-payments-api-bucket

system: You are a concise cloud expert.
  user: Why is web-2 at 93% CPU?
Estimated tokens: 14
```

💡 Two new things in this file:
- `raise ValueError(...)` **stops the program with an error** when the environment is invalid. You'll learn how to catch errors in the error-handling lesson.
- `history or []` means *"use `history` if it was given, otherwise an empty list"* — a safe way to handle optional lists (see Common mistake 8 to learn why we don't write `history=[]`).

---

## ⚠️ Common mistakes

### 1. Forgetting the brackets when calling 🔴 (no error!)
```python
❌ print(show)
```
```
<function show at 0x7ff0ddb2b1a0>
```
```python
✅ print(show())
```

### 2. Calling a function before it's defined
```python
❌ say_hi()
def say_hi():
    print("hi")
```
```
NameError: name 'say_hi' is not defined
```
✅ Define functions first (usually at the top of the file), then call them.

### 3. Missing an argument
```python
❌ greet()
```
```
TypeError: greet() missing 1 required positional argument: 'name'
```
```python
✅ greet("Asha")
```

### 4. Too many arguments
```python
❌ greet("a", "b")
```
```
TypeError: greet() takes 1 positional argument but 2 were given
```

### 5. Using `print` instead of `return`
```python
❌ def add(a, b):
    print(a + b)
total = add(2, 3) + 10
```
```
TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'
```
```python
✅ def add(a, b):
    return a + b
```
Without `return`, the function gives back `None`.

### 6. A default parameter before a normal one
```python
❌ def f(a=1, b):
```
```
SyntaxError: parameter without a default follows parameter with a default
```
```python
✅ def f(b, a=1):
```

### 7. Changing a global variable inside a function
```python
❌ count = 0
def inc():
    count = count + 1
inc()
```
```
UnboundLocalError: cannot access local variable 'count' where it is not associated with a value
```
```python
✅ def inc(count):
    return count + 1
count = inc(count)
```

### 8. A list as a default value 🔴 (no error, data leaks between calls!)
```python
❌ def add_item(item, items=[]):
    items.append(item)
    return items
print(add_item("a"))    # ['a']
print(add_item("b"))    # ['a', 'b']  ← "a" is still there!
```
```python
✅ def add_item(item, items=None):
    items = items or []
    items.append(item)
    return items
```
The default list is created **once** and shared by every call. Use `None` and create a new list inside.

### 9. Missing indentation in the body
```python
❌ def f(x):
return x
```
```
IndentationError: expected an indented block after function definition on line 1
```

---

## Quick recap

| Concept | Example |
|---|---|
| Define | `def check(cpu):` |
| Call | `check(95)` |
| Docstring | `"""What this function does."""` |
| Return a value | `return cpu > 90` |
| Return several | `return low, high` → `low, high = f()` |
| Default value | `def f(count=1):` |
| Keyword argument | `f(count=3)` |
| Local vs global | variables inside a function stay inside |
| Any positional args | `def f(*args):` |
| Any keyword args | `def f(**kwargs):` |
| Unpack into a call | `f(*my_list)`, `f(**my_dict)` |
| Type hints | `def f(x: int) -> str:` |
| lambda | `key=lambda item: item[1]` |

---

## 🏋️ Exercises

Create each file inside the `lesson-08-functions` folder and run it. Try first, then check the solution.

### Exercise 1 — Greeting function 🟢 Easy
Create `ex1_greet.py`. Write `greet(name, greeting="Hello")` that **returns** the greeting text. Call it three ways and print:
```
Hello, Alex!
Namaste, Asha!
Good morning, Ravi!
```
(The third call should use keyword arguments in a different order: `greet(greeting=..., name=...)`.)

✅ Solution: [`solutions/ex1_greet.py`](solutions/ex1_greet.py)

### Exercise 2 — Temperature functions 🟢 Easy
Create `ex2_temperature.py` with two functions: `c_to_f(celsius)` and `f_to_c(fahrenheit)`. Use a loop over `[0, 25, 36.6, 100]` and print:
```
    0°C =   32.0°F
   25°C =   77.0°F
 36.6°C =   97.9°F
  100°C =  212.0°F
98.6°F = 37.0°C
```
✅ Solution: [`solutions/ex2_temperature.py`](solutions/ex2_temperature.py)

### Exercise 3 — Cloud cost calculator 🟡 Medium
Create `ex3_cost_calculator.py` with `HOURS_PER_MONTH = 730` and two functions:
- `server_cost(cost_per_hour, count=1)` → returns **both** monthly and yearly cost
- `apply_discount(amount, percent=0)` → returns the amount after the discount

For `0.0416` per hour and 3 servers, print:
```
Monthly : $91.10
Yearly  : $1,093.25
Yearly with 20% discount: $874.60
Single server monthly   : $30.37
```
✅ Solution: [`solutions/ex3_cost_calculator.py`](solutions/ex3_cost_calculator.py)

### Exercise 4 — Config validator 🟡 Medium
Create `ex4_validators.py` with:
- `is_valid_env(env)` → `True` if it's dev, staging or prod (ignore spaces and case)
- `is_valid_port(port_text)` → `True` if it's a whole number from 1 to 65535
- `validate_config(config)` → returns a **list of error messages** (empty list = valid). Check that `app`, `env` and `port` exist, and that env and port are valid.

Test it with:
```python
configs = [
    {"app": "payments", "env": "prod", "port": "8080"},
    {"app": "search", "env": "qa", "port": "99999"},
    {"env": "dev", "port": "abc"},
]
```
Print:
```
payments   OK
search     INVALID: invalid env 'qa'; invalid port '99999'
<no name>  INVALID: missing 'app'; invalid port 'abc'
```
💡 Hint: in `is_valid_port`, check `isdigit()` **first** with `and` — thanks to short-circuiting, `int()` only runs on valid text.

✅ Solution: [`solutions/ex4_validators.py`](solutions/ex4_validators.py)

### Exercise 5 — AI prompt builder 🔴 Hard
Create `ex5_prompt_builder.py` with three functions:
- `estimate_tokens(text)` → about 4 characters per token (at least 1)
- `build_context(chunks, max_chunks=2)` → joins the first `max_chunks` chunks, each on its own line starting with `- `
- `build_messages(question, chunks, history=None, max_chunks=2, **settings)` → returns a dict with a `"messages"` list (a system message containing the context, any history, then the user question) **plus** every extra setting

Test it with:
```python
chunks = [
    "Pods restart when they run out of memory.",
    "Use kubectl describe pod to see restart reasons.",
    "Kubernetes was first released in 2014.",
]
request = build_messages("Why does my pod keep restarting?", chunks,
                         max_chunks=2, model="small-model", temperature=0.2)
```
Print:
```
[system]
Answer using ONLY the context below.
Context:
- Pods restart when they run out of memory.
- Use kubectl describe pod to see restart reasons.

[user]
Why does my pod keep restarting?

Settings: {'model': 'small-model', 'temperature': 0.2}
Messages: 2 | Estimated tokens: 43
```
💡 This is how a real **RAG** request is built: the best chunks go into the system message as context, and the AI is told to answer only from them.

✅ Solution: [`solutions/ex5_prompt_builder.py`](solutions/ex5_prompt_builder.py)

---

➡️ **Next:** Lesson 09 — Project #1: Cloud Cost Estimator CLI (everything from Lessons 01–08 in one program)
