# Lesson 15 — Classes: SDKs के अंदर के Objects को समझना

🌐 [English](README.md) | **हिंदी**

🎯 **Interview prep:** इस lesson के [Interview questions & answers](interview-questions.hi.md)

Lesson 17 से आप ऐसा code लिखेंगे:

```python
client = boto3.client("bedrock-runtime")
response = client.converse(modelId="...", messages=messages)
```

`client` एक **object** है, जो एक **class** से बना है, और `converse()` उसका एक **method** है। हर cloud SDK और AI library ऐसे ही बनी है। यह lesson classes के बारे में **बस उतना** सिखाता है जितना SDK code को confidently पढ़ने और use करने के लिए चाहिए — और जब code clean बने, तब अपनी छोटी classes लिखने के लिए।

> 💡 यह lesson जानबूझकर short है। Professional Python में "object-oriented programming" (OOP) बहुत deep जाता है, लेकिन cloud और GenAI काम में आप ज़्यादातर दूसरों की लिखी classes **use** करते हैं। यह lesson समझ आ गया, तो SDK code अजीब नहीं लगेगा।

| # | Topic | File |
|---|---|---|
| 1 | Objects तो आप पहले से use कर रहे हैं | [`01_objects_everywhere.py`](01_objects_everywhere.py) |
| 2 | आपकी पहली class: `__init__` और `self` | [`02_your_first_class.py`](02_your_first_class.py) |
| 3 | Methods और `__str__` | [`03_methods.py`](03_methods.py) |
| 4 | Inheritance | [`04_inheritance.py`](04_inheritance.py) |
| 5 | Dataclasses | [`05_dataclasses.py`](05_dataclasses.py) |
| 6 | Real-world example: AI SDKs जैसी classes | [`06_real_world_example.py`](06_real_world_example.py) |

```powershell
python lesson-15-classes\01_objects_everywhere.py
```

---

## 1. Objects तो आप पहले से use कर रहे हैं

▶️ Code: [`01_objects_everywhere.py`](01_objects_everywhere.py) · Run: `python lesson-15-classes\01_objects_everywhere.py`

**Python में हर value एक object है।** Object के पास होता है:

| | क्या है | कैसे use करें | Example |
|---|---|---|---|
| **Attribute** | object पर stored data | `object.name` — brackets **नहीं** | `path.suffix` → `'.csv'` |
| **Method** | object जो action कर सकता है | `object.name()` — brackets **के साथ** | `text.upper()` → `'PAYMENTS-API'` |

**Class** एक **blueprint** है, जो बताता है कि उसके objects के पास कौन से attributes और methods होंगे। `str`, `list`, `dict`, `Path` और `requests.Session` — ये सब classes हैं:

```python
type("payments-api")          # <class 'str'>
type(["web-1"])               # <class 'list'>
type(Path("reports"))         # WindowsPath (Mac/Linux पर PosixPath)
```

एक class से कई **objects** (इन्हें **instances** भी कहते हैं) बन सकते हैं, और हर एक का अपना data होता है — `"web"` और `"db"` दोनों `str` objects हैं, पर अलग text रखते हैं।

| Real world | Python |
|---|---|
| घर का **blueprint** | **class** — `str`, `Server` |
| उससे बने **घर** | **objects** — `"web"`, `Server("web-1", 45)` |
| rooms / doors | **attributes** / **methods** |

---

## 2. आपकी पहली class: `__init__` और `self`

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
| `class Server:` | नई class define करो (class names **CapitalWords** में) |
| `__init__` | हर नया object बनते ही **automatically** run होता है — object का data set करता है |
| `self` | **वो object जो बन रहा है / use हो रहा है**। Python इसे खुद pass करता है |
| `self.name = name` | value `name` को **object पर** store करो, उसके attribute `name` के रूप में |

Objects बनाने के लिए **class को function की तरह call करो** — यह आपके लिए `__init__` run करता है (आप `self` pass नहीं करते):

```python
web = Server("web-1", 45.0)
db = Server("db-1", 92.5, region="us-east-1")

web.cpu          # 45.0
db.region        # 'us-east-1'
web.cpu = 61.0   # attributes change हो सकते हैं
```

हर object **अपना** data रखता है। Objects की list बिल्कुल dicts की list (Lesson 07) जैसी काम करती है, बस syntax cleaner है: `server["cpu"]` की जगह `server.cpu`।

---

## 3. Methods और `__str__`

▶️ Code: [`03_methods.py`](03_methods.py) · Run: `python lesson-15-classes\03_methods.py`

**Method** एक function है जो class के **अंदर** लिखा होता है। उसका पहला parameter हमेशा `self` होता है, ताकि वो object का data read और change कर सके:

```python
class Server:
    HOURS_PER_MONTH = 730              # class attribute: सारे servers में shared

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
        self.running = False           # method object को change कर सकता है

    def __str__(self) -> str:          # print() क्या दिखाए
        return f"{self.name} ({self.status()})"
```

```python
web = Server("web-1", 93.5, 0.096)
web.status()          # 'CRITICAL'
web.stop()
print(web)            # web-1 (STOPPED)
```

**`self` आता कहाँ से है?** `web.status()` असल में `Server.status(web)` लिखने का short तरीका है — dot से पहले वाला object Python `self` बनाकर pass करता है। इसलिए definition में `self` लिखते हैं, पर call में **नहीं**।

**Special methods** के नाम में double underscores होते हैं (इन्हें "dunder" methods कहते हैं)। ये आपके objects को Python के built-in features के साथ चलने देते हैं:

| Method | किससे use होगा | Example |
|---|---|---|
| `__init__` | `Server(...)` | object बनाना |
| `__str__` | `print(obj)`, `str(obj)`, f-strings | readable description |
| `__len__` | `len(obj)` | अंदर कितने items हैं |

---

## 4. Inheritance

▶️ Code: [`04_inheritance.py`](04_inheritance.py) · Run: `python lesson-15-classes\04_inheritance.py`

**Inheritance** से existing class से नई class बनती है। नई class (**child**) को **parent** का सब कुछ मिलता है, और वो चीज़ें add या change कर सकती है:

```python
class CloudResource:
    def __init__(self, name, region):
        self.name = name
        self.region = region

    def monthly_cost(self):
        return 0.0

    def describe(self):
        return f"{type(self).__name__} {self.name}: ${self.monthly_cost():.2f}/month"


class VirtualMachine(CloudResource):           # VirtualMachine एक CloudResource है
    def __init__(self, name, region, price_per_hour):
        super().__init__(name, region)          # name और region parent set करे
        self.price_per_hour = price_per_hour

    def monthly_cost(self):                     # override: parent का version replace
        return self.price_per_hour * 730
```

| Word | Meaning |
|---|---|
| `class Child(Parent):` | Child, Parent से inherit करता है |
| `super().__init__(...)` | parent का `__init__` भी run करो |
| **override** | same name का method लिखकर parent का version replace करना |
| **polymorphism** | एक ही loop VMs और buckets पर `r.monthly_cost()` call करता है, और हर एक **अपना** version use करता है |

```
VirtualMachine web-1 in ap-south-1: $70.08/month
StorageBucket logs in ap-south-1: $11.50/month
VirtualMachine db-1 in us-east-1: $140.16/month
Total: $221.74
```

💡 **Inheritance आप Lesson 12 में पहले ही use कर चुके हैं:** `class ConfigError(Exception):` — `ConfigError` एक `Exception` **है**, इसीलिए `except Exception` उसे catch करता है।

---

## 5. Dataclasses

▶️ Code: [`05_dataclasses.py`](05_dataclasses.py) · Run: `python lesson-15-classes\05_dataclasses.py`

बहुत सी classes बस **data hold** करती हैं। हर field के लिए `__init__` में `self.x = x` लिखना boring है। `@dataclass` आपकी listed fields से यह खुद लिख देता है:

```python
from dataclasses import dataclass, field, asdict

@dataclass
class Message:
    role: str
    content: str

m = Message("user", "Why is my pod restarting?")
print(m)        # Message(role='user', content='Why is my pod restarting?')
asdict(m)       # {'role': 'user', 'content': '...'} -> json.dumps के लिए ready (Lesson 11)
```

Free में मिलता है: `__init__`, readable print, और `==` जो data compare करता है। Defaults और methods भी चलते हैं:

```python
@dataclass
class ServerSpec:
    name: str
    cpu: float
    region: str = "ap-south-1"
    tags: list[str] = field(default_factory=list)    # हर object के लिए NEW empty list

    def is_busy(self) -> bool:
        return self.cpu > 90
```

💡 `@dataclass` एक **decorator** है — class या function के ऊपर `@` से शुरू होने वाली line, जो उसमें extra behaviour add करती है। Decorators फिर से Phase 4 में FastAPI के साथ दिखेंगे (`@app.get("/")`)।

💡 AI और cloud code में data shapes अक्सर dataclasses होते हैं, या popular **Pydantic** library की ऐसी ही classes — जो आप Phase 4 में use करेंगे।

---

## 6. Real-world example: AI SDKs जैसी classes

▶️ Code: [`06_real_world_example.py`](06_real_world_example.py) · Run: `python lesson-15-classes\06_real_world_example.py`

दो classes, real AI code जैसी:

| Class | Job | दिखाती है |
|---|---|---|
| `ChatSession` | system prompt और message history रखती है; roles validate करती है; सिर्फ़ recent messages भेजती है | attributes, methods, `raise`, `__len__`, अंदर एक dataclass |
| `FakeAIClient` | real SDK client जैसी: **एक बार बनाओ, फिर methods call करो** | `client.converse(...)` जो nested dict return करता है |

```python
client = FakeAIClient(model="small-model")        # जैसे: boto3.client("bedrock-runtime")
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

### 🌍 इस lesson से real SDK code पढ़ना

| Real code (आगे के lessons) | यह क्या है |
|---|---|
| `s3 = boto3.client("s3")` | एक **object** (client) बनाना |
| `s3.list_buckets()` | उस पर एक **method** call करना |
| `session = requests.Session()` | Lesson 14 — `Session` एक **class** है |
| `session.headers.update({...})` | एक **attribute** (`headers`) जो खुद methods वाला object है |
| `response.status_code`, `response.json()` | एक attribute, और एक method |
| `except botocore.exceptions.ClientError:` | एक **exception class** (inheritance, Lesson 12) |
| `class Answer(BaseModel):` | Pydantic के `BaseModel` से **inheritance** (Phase 4) |

---

## ⚠️ Common mistakes

### 1. Method में `self` भूल जाना
```python
❌ class Server:
    def is_busy():
        return True
Server().is_busy()
```
```
TypeError: Server.is_busy() takes 0 positional arguments but 1 was given
```
✅ `def is_busy(self):` — Python हमेशा object को first argument बनाकर pass करता है।

### 2. Data store करते समय `self.` भूल जाना
```python
❌ def __init__(self, name):
    name = name           # बस local variable - खो जाता है
print(Server("web").name)
```
```
AttributeError: 'Server' object has no attribute 'name'
```
✅ `self.name = name`

### 3. Data read करते समय `self.` भूल जाना
```python
❌ def show(self):
    return name
```
```
NameError: name 'name' is not defined. Did you mean: 'self.name'?
```

### 4. `__init__` की spelling गलत
```python
❌ def _init_(self, name):       # दोनों तरफ़ एक underscore
Server("web")
```
```
TypeError: Server() takes no arguments
```
✅ आगे और पीछे **दो** underscores: `__init__`।

### 5. Argument missing
```python
❌ Server()
```
```
TypeError: Server.__init__() missing 1 required positional argument: 'name'
```

### 6. Child class में `super().__init__()` भूल जाना
```python
❌ class VM(Base):
    def __init__(self, name, price):
        self.price = price               # parent ने self.name कभी set नहीं किया
print(VM("web", 1).name)
```
```
AttributeError: 'VM' object has no attribute 'name'
```
✅ पहले `super().__init__(name)` call करो।

### 7. `__str__` के बिना object print करना 🔴 (error नहीं, बेकार output!)
```python
❌ print(Server("web"))      # <__main__.Server object at 0x7f0c161370e0>
```
✅ `__str__` method add करो — या `@dataclass` use करो, जो खुद अच्छे से print होता है।

### 8. Class attribute में list 🔴 (error नहीं, data सारे objects में shared!)
```python
❌ class Server:
    tags = []                    # एक ही list, हर Server में shared
a, b = Server("a"), Server("b")
a.tags.append("prod")
print(b.tags)                    # ['prod']  ← b को a का tag मिल गया!
```
```python
✅ def __init__(self, name):
    self.tags = []               # हर object के लिए NEW list
```
Lesson 08 के mutable default argument वाला same trap। Dataclasses में `field(default_factory=list)` use करो।

---

## Quick recap

| Concept | Example |
|---|---|
| Class | `class Server:` (CapitalWords) |
| Constructor | `def __init__(self, name):` |
| Attribute | `self.name = name` → `web.name` |
| Object बनाना | `web = Server("web-1", 45.0)` |
| Method | `def status(self):` → `web.status()` |
| Class attribute | class के अंदर `HOURS_PER_MONTH = 730` |
| अच्छे से print | `def __str__(self): return ...` |
| `len()` support | `def __len__(self): return ...` |
| Inheritance | `class VM(CloudResource):` + `super().__init__(...)` |
| Class check करना | `isinstance(obj, Server)`, `type(obj)` |
| Dataclass | `@dataclass` + type hints वाली fields |
| Dict में बदलना | `asdict(obj)` |

---

## 🏋️ Exercises

हर file `lesson-15-classes` folder के अंदर बनाओ और run करो। पहले खुद try करो, फिर solution देखो।

### Exercise 1 — एक Server class 🟢 Easy
`ex1_server_class.py` बनाओ: `Server` class (`name`, `cpu`), method `is_busy()` (CPU 80 से ऊपर) और `__str__`। तीन servers बनाकर print करो:
```
web-1: 45.0% (ok)
web-2: 91.5% (BUSY)
db-1: 80.0% (ok)
Busy: ['web-2']
```
✅ Solution: [`solutions/ex1_server_class.py`](solutions/ex1_server_class.py)

### Exercise 2 — Budget tracker 🟢 Easy
`ex2_budget_tracker.py` बनाओ: `Budget(limit)` class जो costs एक dict में store करे, और जिसमें हों `add_cost(name, amount)` (negative amount पर `ValueError`), `spent()`, `remaining()` और `status()` (OK / 80% से WARNING / 100% से ऊपर EXCEEDED)। Print करो:
```
Spent $325.50, remaining $174.50 -> OK (65%)
Spent $445.50, remaining $54.50 -> WARNING (89%)
By service: {'ec2': 400, 's3': 45.5}
```
(Budget 500; ec2 280 और s3 45.5 add करो; फिर ec2 120 और।)

✅ Solution: [`solutions/ex2_budget_tracker.py`](solutions/ex2_budget_tracker.py)

### Exercise 3 — Objects की inventory 🟡 Medium
`ex3_inventory.py` बनाओ: `Server(name, cpu, price_per_hour)` class (`monthly_cost()` के साथ), और `Inventory` class जिसमें `add()` (duplicate names reject), `remove(name)`, `busiest()`, `total_cost()` और `__len__` हों। Print करो:
```
3 servers, $280.32/month, busiest: web-2
2 servers, $210.24/month, busiest: db-1
Error: db-1 already exists
```
✅ Solution: [`solutions/ex3_inventory.py`](solutions/ex3_inventory.py)

### Exercise 4 — Cloud resources के साथ inheritance 🟡 Medium
`ex4_resources.py` बनाओ: parent class `CloudResource(name)` और तीन children, हर एक का अपना `monthly_cost()`:
- `VirtualMachine(name, price_per_hour, count=1)` → `price × count × 730`
- `StorageBucket(name, size_gb)` → `size_gb × 0.023`
- `LoadBalancer(name)` → `0.0225 × 730` (इसे अपना `__init__` भी नहीं चाहिए)

`__str__` सिर्फ़ **parent** में रखो, और print करो:
```
VirtualMachine  web        $  210.24
StorageBucket   logs       $   27.60
LoadBalancer    public-lb  $   16.43
VirtualMachine  db         $  140.16
TOTAL                      $  394.43
```
💡 `type(self).__name__` parent के method के अंदर भी **child** class का name देता है।

✅ Solution: [`solutions/ex4_resources.py`](solutions/ex4_resources.py)

### Exercise 5 — AI conversations के लिए ChatSession 🔴 Hard
`ex5_chat_session.py` बनाओ: `Message` dataclass (`role`, `content`) और `ChatSession(system, max_recent=2)` class, जिसमें हों:
- `add_user(text)` और `add_assistant(text)` — text strip करो; empty text पर `ValueError`
- `request()` — `{"system": ..., "messages": [...]}` return करे, सिर्फ़ last `max_recent` messages dicts के रूप में
- `estimated_tokens()` — लगभग 4 characters = 1 token, system prompt + recent messages के लिए
- `__len__` — stored messages की संख्या

एक user question, एक assistant answer, और `"  It says OOMKilled. What now?  "` add करके print करो:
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
(Question: `"How do I see why a pod restarted?"` → answer `"Run kubectl describe pod and check the events."`)

💡 `_` से शुरू होने वाला method name (जैसे `_add`) एक convention है, जिसका मतलब है *"सिर्फ़ class के अंदर use के लिए"*।

✅ Solution: [`solutions/ex5_chat_session.py`](solutions/ex5_chat_session.py)

---

## 🎉 Phase 2 के lessons complete!

अब आप files, JSON और YAML read/write कर सकते हैं; errors और retries handle कर सकते हैं; libraries install और secrets manage कर सकते हैं; web APIs call कर सकते हैं; और SDKs के अंदर की classes समझते हैं। Cloud से बात शुरू करने के लिए बस इतना ही चाहिए।

➡️ **Next:** [Lesson 16 — **Project #2**](../lesson-16-project-log-analyzer/) (optional), जो इस phase को एक tool में जोड़ता है। फिर Phase 3 — Python on the Cloud, **boto3** से शुरू।
