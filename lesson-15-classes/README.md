# Lesson 15 — Classes: Understanding the Objects Inside SDKs

🌐 **English** | [हिंदी](README.hi.md)

🎯 **Interview prep:** [Interview questions & answers](interview-questions.md) for this lesson

From Lesson 17 on, you'll write code like this:

```python
client = boto3.client("bedrock-runtime")
response = client.converse(modelId="...", messages=messages)
```

`client` is an **object**, created from a **class**, and `converse()` is one of its **methods**. Every cloud SDK and AI library is built this way. This lesson teaches you **just enough** about classes to read and use that code confidently — and to write small classes of your own when they make your code cleaner.

> 💡 This is a short lesson on purpose. Professional Python goes much deeper into "object-oriented programming" (OOP), but for cloud and GenAI work you mainly **use** classes that others wrote. If you understand this lesson, SDK code won't look strange anymore.

| # | Topic | File |
|---|---|---|
| 1 | You've been using objects all along | [`01_objects_everywhere.py`](01_objects_everywhere.py) |
| 2 | Your first class: `__init__` and `self` | [`02_your_first_class.py`](02_your_first_class.py) |
| 3 | Methods and `__str__` | [`03_methods.py`](03_methods.py) |
| 4 | Inheritance | [`04_inheritance.py`](04_inheritance.py) |
| 5 | Dataclasses | [`05_dataclasses.py`](05_dataclasses.py) |
| 6 | Real-world example: classes the way AI SDKs use them | [`06_real_world_example.py`](06_real_world_example.py) |

```powershell
python lesson-15-classes\01_objects_everywhere.py
```

---

## 1. You've been using objects all along

▶️ Code: [`01_objects_everywhere.py`](01_objects_everywhere.py) · Run: `python lesson-15-classes\01_objects_everywhere.py`

**Every value in Python is an object.** An object has:

| | What it is | How you use it | Example |
|---|---|---|---|
| **Attribute** | data stored on the object | `object.name` — **no** brackets | `path.suffix` → `'.csv'` |
| **Method** | an action the object can do | `object.name()` — **with** brackets | `text.upper()` → `'PAYMENTS-API'` |

A **class** is the **blueprint** that says what attributes and methods its objects have. `str`, `list`, `dict`, `Path` and `requests.Session` are all classes:

```python
type("payments-api")          # <class 'str'>
type(["web-1"])               # <class 'list'>
type(Path("reports"))         # WindowsPath (PosixPath on Mac/Linux)
```

Many **objects** (also called **instances**) can come from one class, each with its own data — `"web"` and `"db"` are both `str` objects, holding different text.

| Real world | Python |
|---|---|
| a house **blueprint** | a **class** — `str`, `Server` |
| the **houses** built from it | **objects** — `"web"`, `Server("web-1", 45)` |
| the rooms / the doors | **attributes** / **methods** |

---

## 2. Your first class: `__init__` and `self`

▶️ Code: [`02_your_first_class.py`](02_your_first_class.py) · Run: `python lesson-15-classes\02_your_first_class.py`

```python
class Server:
    """A cloud server."""

    def __init__(self, name: str, cpu: float, region: str = "ap-south-1"):
        self.name = name
        self.cpu = cpu
        self.region = region
```

| Part | Meaning |
|---|---|
| `class Server:` | define a new class (class names use **CapitalWords**) |
| `__init__` | runs **automatically** whenever a new object is created — it sets up the object's data |
| `self` | **the object being created / used**. Python passes it in for you |
| `self.name = name` | store the value `name` **on the object**, as its attribute `name` |

Create objects by **calling the class like a function** — this runs `__init__` for you (you don't pass `self`):

```python
web = Server("web-1", 45.0)
db = Server("db-1", 92.5, region="us-east-1")

web.cpu          # 45.0
db.region        # 'us-east-1'
web.cpu = 61.0   # attributes can be changed
```

Each object keeps **its own** data. A list of objects works just like a list of dicts (Lesson 07), with a cleaner syntax: `server.cpu` instead of `server["cpu"]`.

---

## 3. Methods and `__str__`

▶️ Code: [`03_methods.py`](03_methods.py) · Run: `python lesson-15-classes\03_methods.py`

A **method** is a function written **inside** a class. Its first parameter is always `self`, so it can read and change the object's data:

```python
class Server:
    HOURS_PER_MONTH = 730              # class attribute: shared by ALL servers

    def __init__(self, name, cpu, price_per_hour):
        self.name = name
        self.cpu = cpu
        self.price_per_hour = price_per_hour
        self.running = True

    def status(self) -> str:
        if not self.running:
            return "STOPPED"
        return "CRITICAL" if self.cpu > 90 else "OK"

    def stop(self) -> None:
        self.running = False           # a method can change the object

    def __str__(self) -> str:          # what print() shows
        return f"{self.name} ({self.status()})"
```

```python
web = Server("web-1", 93.5, 0.096)
web.status()          # 'CRITICAL'
web.stop()
print(web)            # web-1 (STOPPED)
```

**Where does `self` come from?** `web.status()` is a short way of writing `Server.status(web)` — Python passes the object before the dot as `self`. That's why you write `self` in the definition but **not** in the call.

**Special methods** have double underscores (people call them "dunder" methods) and let your objects work with Python's built-in features:

| Method | Lets you use | Example |
|---|---|---|
| `__init__` | `Server(...)` | create an object |
| `__str__` | `print(obj)`, `str(obj)`, f-strings | a readable description |
| `__len__` | `len(obj)` | number of items inside |

---

## 4. Inheritance

▶️ Code: [`04_inheritance.py`](04_inheritance.py) · Run: `python lesson-15-classes\04_inheritance.py`

**Inheritance** creates a new class from an existing one. The new class (the **child**) gets everything the **parent** has, and can add or change things:

```python
class CloudResource:
    def __init__(self, name, region):
        self.name = name
        self.region = region

    def monthly_cost(self):
        return 0.0

    def describe(self):
        return f"{type(self).__name__} {self.name}: ${self.monthly_cost():.2f}/month"


class VirtualMachine(CloudResource):           # a VirtualMachine IS A CloudResource
    def __init__(self, name, region, price_per_hour):
        super().__init__(name, region)          # let the parent set name and region
        self.price_per_hour = price_per_hour

    def monthly_cost(self):                     # override: replace the parent's version
        return self.price_per_hour * 730
```

| Word | Meaning |
|---|---|
| `class Child(Parent):` | Child inherits from Parent |
| `super().__init__(...)` | run the parent's `__init__` too |
| **override** | write a method with the same name to replace the parent's version |
| **polymorphism** | one loop calls `r.monthly_cost()` on VMs and buckets, and each uses **its own** version |

```
VirtualMachine web-1 in ap-south-1: $70.08/month
StorageBucket logs in ap-south-1: $11.50/month
VirtualMachine db-1 in us-east-1: $140.16/month
Total: $221.74
```

💡 **You already used inheritance in Lesson 12:** `class ConfigError(Exception):` — a `ConfigError` **is an** `Exception`, which is exactly why `except Exception` catches it.

---

## 5. Dataclasses

▶️ Code: [`05_dataclasses.py`](05_dataclasses.py) · Run: `python lesson-15-classes\05_dataclasses.py`

Many classes just **hold data**. Writing `__init__` with `self.x = x` for every field gets boring. `@dataclass` writes it for you from the fields you list:

```python
from dataclasses import dataclass, field, asdict

@dataclass
class Message:
    role: str
    content: str

m = Message("user", "Why is my pod restarting?")
print(m)        # Message(role='user', content='Why is my pod restarting?')
asdict(m)       # {'role': 'user', 'content': '...'} -> ready for json.dumps (Lesson 11)
```

You get for free: `__init__`, a readable print, and `==` that compares the data. Defaults and methods work too:

```python
@dataclass
class ServerSpec:
    name: str
    cpu: float
    region: str = "ap-south-1"
    tags: list[str] = field(default_factory=list)    # a NEW empty list for each object

    def is_busy(self) -> bool:
        return self.cpu > 90
```

💡 `@dataclass` is a **decorator** — a line starting with `@` above a class or function that adds extra behaviour to it. You'll see decorators again with FastAPI in Phase 4 (`@app.get("/")`).

💡 Data shapes in AI and cloud code are often dataclasses, or similar classes from the popular **Pydantic** library — which you'll use in Phase 4.

---

## 6. Real-world example: classes the way AI SDKs use them

▶️ Code: [`06_real_world_example.py`](06_real_world_example.py) · Run: `python lesson-15-classes\06_real_world_example.py`

Two classes, shaped like real AI code:

| Class | Job | Shows |
|---|---|---|
| `ChatSession` | keeps the system prompt and the message history; validates roles; sends only the most recent messages | attributes, methods, `raise`, `__len__`, a dataclass inside |
| `FakeAIClient` | shaped like a real SDK client: **create once, then call methods** | `client.converse(...)` returning a nested dict |

```python
client = FakeAIClient(model="small-model")        # like: boto3.client("bedrock-runtime")
chat = ChatSession(system="You are a concise DevOps assistant.", max_messages=2)

chat.add("user", "Why does my pod restart?")
reply = client.converse(system=chat.system, messages=chat.recent())
chat.add("assistant", reply["output"]["text"])
```

```
Q: Why does my pod restart?
A: Check memory limits.  ({'input_tokens': 5, 'output_tokens': 3})
Q: CPU is at 95%, what now?
A: Add more replicas.  ({'input_tokens': 9, 'output_tokens': 3})
Messages stored: 4 | sent last time: 2 | API calls: 2
Rejected: role must be one of ('user', 'assistant'), got 'admin'
```

### 🌍 Reading real SDK code with this lesson

| Real code (later lessons) | What it is |
|---|---|
| `s3 = boto3.client("s3")` | create an **object** (a client) |
| `s3.list_buckets()` | call a **method** on it |
| `session = requests.Session()` | Lesson 14 — `Session` is a **class** |
| `session.headers.update({...})` | an **attribute** (`headers`) that is itself an object with methods |
| `response.status_code`, `response.json()` | an attribute, and a method |
| `except botocore.exceptions.ClientError:` | an **exception class** (inheritance, Lesson 12) |
| `class Answer(BaseModel):` | **inheritance** from Pydantic's `BaseModel` (Phase 4) |

---

## ⚠️ Common mistakes

### 1. Forgetting `self` in a method
```python
❌ class Server:
    def is_busy():
        return True
Server().is_busy()
```
```
TypeError: Server.is_busy() takes 0 positional arguments but 1 was given
```
✅ `def is_busy(self):` — Python always passes the object as the first argument.

### 2. Forgetting `self.` when storing data
```python
❌ def __init__(self, name):
    name = name           # just a local variable - thrown away
print(Server("web").name)
```
```
AttributeError: 'Server' object has no attribute 'name'
```
✅ `self.name = name`

### 3. Forgetting `self.` when reading data
```python
❌ def show(self):
    return name
```
```
NameError: name 'name' is not defined. Did you mean: 'self.name'?
```

### 4. Misspelling `__init__`
```python
❌ def _init_(self, name):       # one underscore on each side
Server("web")
```
```
TypeError: Server() takes no arguments
```
✅ **Two** underscores before and after: `__init__`.

### 5. Missing an argument
```python
❌ Server()
```
```
TypeError: Server.__init__() missing 1 required positional argument: 'name'
```

### 6. Forgetting `super().__init__()` in a child class
```python
❌ class VM(Base):
    def __init__(self, name, price):
        self.price = price               # the parent never set self.name
print(VM("web", 1).name)
```
```
AttributeError: 'VM' object has no attribute 'name'
```
✅ Call `super().__init__(name)` first.

### 7. Printing an object without `__str__` 🔴 (no error, useless output!)
```python
❌ print(Server("web"))      # <__main__.Server object at 0x7f0c161370e0>
```
✅ Add a `__str__` method — or use `@dataclass`, which prints nicely by itself.

### 8. A list as a class attribute 🔴 (no error, data shared by ALL objects!)
```python
❌ class Server:
    tags = []                    # ONE list, shared by every Server
a, b = Server("a"), Server("b")
a.tags.append("prod")
print(b.tags)                    # ['prod']  ← b got a's tag!
```
```python
✅ def __init__(self, name):
    self.tags = []               # a NEW list for each object
```
Same trap as the mutable default argument in Lesson 08. With dataclasses, use `field(default_factory=list)`.

---

## Quick recap

| Concept | Example |
|---|---|
| Class | `class Server:` (CapitalWords) |
| Constructor | `def __init__(self, name):` |
| Attribute | `self.name = name` → `web.name` |
| Create an object | `web = Server("web-1", 45.0)` |
| Method | `def status(self):` → `web.status()` |
| Class attribute | `HOURS_PER_MONTH = 730` inside the class |
| Print nicely | `def __str__(self): return ...` |
| `len()` support | `def __len__(self): return ...` |
| Inheritance | `class VM(CloudResource):` + `super().__init__(...)` |
| Check the class | `isinstance(obj, Server)`, `type(obj)` |
| Dataclass | `@dataclass` + fields with type hints |
| To a dict | `asdict(obj)` |

---

## 🏋️ Exercises

Create each file inside the `lesson-15-classes` folder and run it. Try first, then check the solution.

### Exercise 1 — A Server class 🟢 Easy
Create `ex1_server_class.py` with a `Server` class (`name`, `cpu`), a method `is_busy()` (CPU above 80) and a `__str__`. Make three servers and print:
```
web-1: 45.0% (ok)
web-2: 91.5% (BUSY)
db-1: 80.0% (ok)
Busy: ['web-2']
```
✅ Solution: [`solutions/ex1_server_class.py`](solutions/ex1_server_class.py)

### Exercise 2 — A budget tracker 🟢 Easy
Create `ex2_budget_tracker.py` with a `Budget(limit)` class that stores costs in a dict, and has `add_cost(name, amount)` (reject negative amounts with `ValueError`), `spent()`, `remaining()` and `status()` (OK / WARNING from 80% / EXCEEDED above 100%). Print:
```
Spent $325.50, remaining $174.50 -> OK (65%)
Spent $445.50, remaining $54.50 -> WARNING (89%)
By service: {'ec2': 400, 's3': 45.5}
```
(Budget 500; add ec2 280 and s3 45.5; then ec2 120 more.)

✅ Solution: [`solutions/ex2_budget_tracker.py`](solutions/ex2_budget_tracker.py)

### Exercise 3 — An inventory of objects 🟡 Medium
Create `ex3_inventory.py` with a `Server(name, cpu, price_per_hour)` class (with `monthly_cost()`), and an `Inventory` class with `add()` (reject duplicate names), `remove(name)`, `busiest()`, `total_cost()` and `__len__`. Print:
```
3 servers, $280.32/month, busiest: web-2
2 servers, $210.24/month, busiest: db-1
Error: db-1 already exists
```
✅ Solution: [`solutions/ex3_inventory.py`](solutions/ex3_inventory.py)

### Exercise 4 — Inheritance with cloud resources 🟡 Medium
Create `ex4_resources.py` with a parent class `CloudResource(name)` and three children, each with its own `monthly_cost()`:
- `VirtualMachine(name, price_per_hour, count=1)` → `price × count × 730`
- `StorageBucket(name, size_gb)` → `size_gb × 0.023`
- `LoadBalancer(name)` → `0.0225 × 730` (it doesn't even need its own `__init__`)

Put a `__str__` in the **parent** only, and print:
```
VirtualMachine  web        $  210.24
StorageBucket   logs       $   27.60
LoadBalancer    public-lb  $   16.43
VirtualMachine  db         $  140.16
TOTAL                      $  394.43
```
💡 `type(self).__name__` gives the name of the **child** class, even inside the parent's method.

✅ Solution: [`solutions/ex4_resources.py`](solutions/ex4_resources.py)

### Exercise 5 — A ChatSession for AI conversations 🔴 Hard
Create `ex5_chat_session.py` with a `Message` dataclass (`role`, `content`) and a `ChatSession(system, max_recent=2)` class with:
- `add_user(text)` and `add_assistant(text)` — strip the text; reject empty text with `ValueError`
- `request()` — returns `{"system": ..., "messages": [...]}` with only the last `max_recent` messages as dicts
- `estimated_tokens()` — about 4 characters per token, for the system prompt + recent messages
- `__len__` — the number of stored messages

Add a user question, an assistant answer, and `"  It says OOMKilled. What now?  "`, then print:
```
Stored messages : 3
Estimated tokens: 27
{
  "system": "You are a helpful cloud assistant.",
  "messages": [
    {
      "role": "assistant",
      "content": "Run kubectl describe pod and check the events."
    },
    {
      "role": "user",
      "content": "It says OOMKilled. What now?"
    }
  ]
}
Rejected: message cannot be empty
```
(Questions: `"How do I see why a pod restarted?"` → answer `"Run kubectl describe pod and check the events."`)

💡 A method name starting with `_` (like `_add`) is a convention meaning *"for use inside the class only"*.

✅ Solution: [`solutions/ex5_chat_session.py`](solutions/ex5_chat_session.py)

---

## 🎉 Phase 2 lessons complete!

You can now read and write files, JSON and YAML; handle errors and retries; install libraries and manage secrets; call web APIs; and understand the classes inside SDKs. That's everything you need to start talking to the cloud.

➡️ **Next:** [Lesson 16 — **Project #2**](../lesson-16-project-log-analyzer/) (optional), which combines this phase into one tool. Then Phase 3 — Python on the Cloud, starting with **boto3**.
