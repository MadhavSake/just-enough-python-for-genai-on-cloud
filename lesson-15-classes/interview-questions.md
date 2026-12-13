# Lesson 15 — Interview Questions & Answers

🌐 **English** | [हिंदी](interview-questions.hi.md) · ⬅️ [Back to lesson](README.md)

Levels: 🟢 Basic · 🟡 Intermediate · 🔴 Tricky

---

### 1. What is the difference between a class and an object? 🟢

<details>
<summary>👀 Show answer</summary>

A **class** is a blueprint; an **object** (instance) is a concrete thing built from it, with its own data. `Server` is a class; `web = Server("web-1", 45)` is an object. One class can create many objects.

</details>

---

### 2. What is the difference between an attribute and a method? 🟢

<details>
<summary>👀 Show answer</summary>

An **attribute** is data stored on an object, accessed without brackets (`response.status_code`). A **method** is a function that belongs to the object, called with brackets (`response.json()`).

</details>

---

### 3. What does `__init__` do? Is it a constructor? 🟢

<details>
<summary>👀 Show answer</summary>

`__init__` runs automatically when an object is created (`Server(...)`) and sets up its starting data (`self.name = name`). People usually call it the constructor; technically the object is created just before by `__new__`, and `__init__` *initialises* it. It must return `None`.

</details>

---

### 4. What is `self`? 🟢

<details>
<summary>👀 Show answer</summary>

`self` is the object the method is working on. `web.status()` is the same as `Server.status(web)` — Python passes the object before the dot as the first argument. `self` is only a naming convention, but always use it.

</details>

---

### 5. What error do you get if you forget `self` in a method definition? 🟡

<details>
<summary>👀 Show answer</summary>

`TypeError: Server.is_busy() takes 0 positional arguments but 1 was given` — Python still passes the object, but the method has no parameter to receive it.

</details>

---

### 6. What is the difference between a class attribute and an instance attribute? 🟡

<details>
<summary>👀 Show answer</summary>

A **class attribute** is defined in the class body and shared by all objects (`HOURS_PER_MONTH = 730`). An **instance attribute** is set on `self` (usually in `__init__`) and belongs to one object. Use class attributes for constants; per-object data goes on `self`.

</details>

---

### 7. Why is `tags = []` as a class attribute a bug? 🔴

<details>
<summary>👀 Show answer</summary>

There is only **one** list, shared by every object, so `a.tags.append("prod")` also shows up in `b.tags`. Create a new list per object in `__init__` (`self.tags = []`), or in a dataclass use `field(default_factory=list)`.

</details>

---

### 8. What are `__str__` and `__repr__`? 🟢

<details>
<summary>👀 Show answer</summary>

Special methods that turn an object into text. `__str__` is the friendly version used by `print()` and f-strings; `__repr__` is the developer version (shown in the REPL and inside lists), ideally looking like code that recreates the object. Without them you see `<__main__.Server object at 0x...>`.

</details>

---

### 9. What are "dunder" methods? Give examples. 🟡

<details>
<summary>👀 Show answer</summary>

Methods with **d**ouble **under**scores that let objects work with Python's built-in syntax: `__init__` (creating), `__str__` (`print`), `__len__` (`len()`), `__eq__` (`==`). You define them; Python calls them.

</details>

---

### 10. What is inheritance? 🟢

<details>
<summary>👀 Show answer</summary>

Creating a new class from an existing one: `class VirtualMachine(CloudResource):`. The child gets all of the parent's attributes and methods and can add new ones or override existing ones. It models an **"is a"** relationship — a VirtualMachine *is a* CloudResource.

</details>

---

### 11. What does `super().__init__()` do, and what happens if you forget it? 🟡

<details>
<summary>👀 Show answer</summary>

It runs the parent class's `__init__`, so the parent can set up its attributes. If the child defines its own `__init__` and forgets it, those attributes are never set: `AttributeError: 'VM' object has no attribute 'name'`.

</details>

---

### 12. What is method overriding? What is polymorphism? 🟡

<details>
<summary>👀 Show answer</summary>

**Overriding**: a child defines a method with the same name as the parent's, replacing it (`monthly_cost()` in `VirtualMachine`). **Polymorphism**: different classes answer the same method call in their own way, so one loop `for r in resources: r.monthly_cost()` works for VMs, buckets and load balancers.

</details>

---

### 13. `isinstance(x, C)` vs `type(x) is C` — which should you use? 🟡

<details>
<summary>👀 Show answer</summary>

`isinstance` is usually right: it is also `True` for subclasses (`isinstance(vm, CloudResource)` → `True`). `type(x) is C` checks the exact class only, ignoring inheritance.

</details>

---

### 14. Why do custom exceptions inherit from `Exception`? 🟡

<details>
<summary>👀 Show answer</summary>

So they behave like every other error: they can be raised, carry a message, and be caught by `except ConfigError` or by a broader `except Exception`. Libraries do the same — e.g. `botocore.exceptions.ClientError` and `requests.exceptions.HTTPError` are classes in an exception hierarchy.

</details>

---

### 15. What is a dataclass and when would you use one? 🟢

<details>
<summary>👀 Show answer</summary>

A class decorated with `@dataclass` that auto-generates `__init__`, `__repr__` and `__eq__` from its typed fields. Use it for classes that mainly **hold data**: messages, configs, API results. `asdict()` turns it into a dict, ready for JSON.

</details>

---

### 16. Why must a list default in a dataclass use `field(default_factory=list)`? 🔴

<details>
<summary>👀 Show answer</summary>

`tags: list = []` would share one list between all objects (the mutable-default trap), so dataclasses refuse it with `ValueError: mutable default <class 'list'> for field tags is not allowed: use default_factory`. `default_factory=list` calls `list()` to make a fresh list for each object.

</details>

---

### 17. What is a decorator? 🟡

<details>
<summary>👀 Show answer</summary>

A line starting with `@` above a function or class that wraps it with extra behaviour. `@dataclass` adds generated methods to a class; later you'll see `@app.get("/")` in FastAPI, which registers a function as a web route.

</details>

---

### 18. What does a leading underscore like `_add()` mean? 🟡

<details>
<summary>👀 Show answer</summary>

A **convention**: "internal — not part of the public interface, don't call it from outside". Python does not block access; it's a signal to other developers. Many SDKs have `_private` helpers you shouldn't rely on.

</details>

---

### 19. In `client = boto3.client("s3"); client.list_buckets()`, explain each part in OOP terms. 🟡

<details>
<summary>👀 Show answer</summary>

`boto3.client("s3")` is a factory function that **creates and returns an object** (an S3 client, an instance of a generated class). `client` is a variable holding that object. `list_buckets()` is a **method** on it — it uses the client's stored settings (region, credentials) via `self` and returns a dict.

</details>

---

### 20. Why do SDKs use a long-lived client object instead of plain functions? 🔴

<details>
<summary>👀 Show answer</summary>

The object keeps **state** that every call needs — credentials, region, retry settings, timeouts and a pool of open HTTP connections. Create it once and reuse it (like `requests.Session` in Lesson 14); creating a new client for every call is slower and repeats setup.

</details>

---

### 21. When should you NOT write a class? 🔴

<details>
<summary>👀 Show answer</summary>

When a function and a dict are enough. If a "class" has only `__init__` and one method, a plain function is usually simpler. Write a class when data and the actions on it belong together and you'll create several objects or keep state between calls — e.g. a `ChatSession` that holds history.

</details>
