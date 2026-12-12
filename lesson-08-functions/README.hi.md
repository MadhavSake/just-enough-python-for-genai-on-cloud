# Lesson 08 — Functions: Reusable code लिखना

🌐 [English](README.md) | **हिंदी**

🎯 **Interview prep:** इस lesson के [Interview questions और answers](interview-questions.hi.md)

आप Lesson 01 से functions **use** कर रहे हैं: `print()`, `len()`, `sorted()`। अब आप **अपने functions लिखेंगे**। Function logic के एक piece को name देता है, जैसे `monthly_cost()` या `build_messages()`, ताकि आप उसे कहीं भी reuse कर सकें, एक ही जगह fix कर सकें, और code पढ़ने में easy रहे। हर real cloud script और AI app छोटे-छोटे functions से बनता है।

हर topic की अपनी अलग file है। इन्हें order में एक-एक करके run करें:

| # | Topic | File |
|---|---|---|
| 1 | Functions define और call करना | [`01_defining_functions.py`](01_defining_functions.py) |
| 2 | Parameters और `return` | [`02_parameters_return.py`](02_parameters_return.py) |
| 3 | Default values और keyword arguments | [`03_default_keyword_args.py`](03_default_keyword_args.py) |
| 4 | Scope: local और global variables | [`04_scope.py`](04_scope.py) |
| 5 | `*args` और `**kwargs` | [`05_args_kwargs.py`](05_args_kwargs.py) |
| 6 | Type hints, functions as values, `lambda` | [`06_more_function_tools.py`](06_more_function_tools.py) |
| 7 | Real-world example | [`07_real_world_example.py`](07_real_world_example.py) |

```powershell
python lesson-08-functions\01_defining_functions.py
```
हर file run करने के बाद नीचे उसका section पढ़ें और output को code से match करें।

---

## 1. Functions define और call करना

▶️ Code: [`01_defining_functions.py`](01_defining_functions.py) · Run: `python lesson-08-functions\01_defining_functions.py`

`def` ("define"), एक name, brackets और colon use करें। Body indented होती है:

```python
def show_banner():
    """Print a banner."""            # docstring: function को describe करता है
    print("=" * 30)
    print("   Cloud Health Report")
    print("=" * 30)
```

**Function define करने से वह run नहीं होता।** उसे brackets के साथ **call** करना पड़ता है:

```python
show_banner()
show_banner()     # जितनी बार चाहें reuse करें
```

`def` के ठीक नीचे triple quotes वाली line **docstring** है। यह बताती है कि function क्या करता है, और `help(show_banner)` इसे दिखाता है।

**Functions क्यों use करें?**
1. **एक बार लिखें, कई बार use करें**: copy-paste नहीं
2. **Bug एक ही जगह fix करें**: हर caller को fix मिल जाता है
3. **Logic को name दें**: `monthly_cost(...)` formula से ज़्यादा easy पढ़ा जाता है

💡 Function names के rules variable names जैसे ही हैं: `snake_case`, और आम तौर पर एक **verb**: `get_cost`, `check_health`, `build_prompt`।

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** `check_server()`, `create_bucket()`, `send_alert()`: हर task का अपना function
- **GenAI:** `build_prompt()`, `call_model()`, `clean_answer()`: AI app छोटे functions की एक chain है

---

## 2. Parameters और `return`

▶️ Code: [`02_parameters_return.py`](02_parameters_return.py) · Run: `python lesson-08-functions\02_parameters_return.py`

**Parameters** वो inputs हैं जो function accept करता है। आप जो values pass करते हैं उन्हें **arguments** कहते हैं:

```python
def greet(name):            # name एक parameter है
    print(f"Hello, {name}!")

greet("Asha")               # "Asha" एक argument है
```

**`return`** caller को value **वापस** भेजता है, ताकि आप उसे store और use कर सकें:

```python
def monthly_cost(cost_per_hour, hours):
    return cost_per_hour * hours

web_cost = monthly_cost(0.05, 730)     # 36.5
```

**`print` vs `return`**: इस lesson का सबसे important difference:

| | `print` | `return` |
|---|---|---|
| Screen पर text दिखाता है | ✅ | ❌ |
| Value वापस देता है | ❌ (`None` देता है) | ✅ |
| Result को math या दूसरे code में use कर सकते हैं? | ❌ | ✅ |

```python
x = add_print(2, 3)     # 5 print करता है, लेकिन x None है
y = add_return(2, 3)    # कुछ print नहीं करता, लेकिन y 5 है
```

`return` function को तुरंत **end** भी कर देता है, checks के लिए useful है:

```python
def status(cpu):
    if cpu > 90:
        return "CRITICAL"
    if cpu > 75:
        return "WARNING"
    return "OK"
```

**कई values return करना**: Python उन्हें tuple में pack करता है, और आप उसे unpack करते हैं:

```python
def min_max(values):
    return min(values), max(values)

low, high = min_max([45, 93, 78])
```

💡 बिना `return` वाला function `None` वापस देता है।

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** `cost = monthly_cost(price, hours)`, फिर इसे total में add करें; `status = health_status(cpu)`, फिर decide करें कि alert भेजना है या नहीं
- **GenAI:** `answer = call_model(prompt)`, फिर उसे clean करें, check करें और दिखाएँ। अगर function सिर्फ़ `print` करे तो इनमें से कुछ भी काम नहीं करेगा

---

## 3. Default values और keyword arguments

▶️ Code: [`03_default_keyword_args.py`](03_default_keyword_args.py) · Run: `python lesson-08-functions\03_default_keyword_args.py`

**Default value** तब use होती है जब caller वह argument pass नहीं करता:

```python
def monthly_cost(cost_per_hour, count=1, hours=730):
    return cost_per_hour * count * hours

monthly_cost(0.05)            # count=1, hours=730 → 36.50
monthly_cost(0.05, 3)         # count=3           → 109.50
```

**Keyword arguments** में parameter का name लिखते हैं, इसलिए order matter नहीं करता और कुछ arguments skip कर सकते हैं:

```python
monthly_cost(0.05, hours=100)                       # count skip
monthly_cost(hours=100, cost_per_hour=0.05, count=2)
```

इनसे calls पढ़ने में भी बहुत easy हो जाती हैं:

```python
create_server("web-1", "small", True)                    # True क्या है?
create_server(name="web-1", size="small", public=True)   # clear!
```

⚠️ **Rule:** defaults **वाले** parameters बिना defaults वाले parameters के **बाद** आने चाहिए: `def f(a, b=1):` ✅ — `def f(a=1, b):` ❌

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** `create_server(name, size="small", region="ap-south-1")`: sensible defaults, सिर्फ़ ज़रूरी चीज़ें override करें
- **GenAI:** AI SDKs में यह हर जगह use होता है: `ask(question, model="small-model", temperature=0.7, max_tokens=500)`

---

## 4. Scope: local और global variables

▶️ Code: [`04_scope.py`](04_scope.py) · Run: `python lesson-08-functions\04_scope.py`

**Scope** का मतलब है कि variable कहाँ exist करता है।

| | कहाँ बनता है | कहाँ exist करता है |
|---|---|---|
| **Local** variable | function के अंदर | सिर्फ़ उसी function के अंदर |
| **Global** variable | file के top level पर | file में हर जगह |

```python
def calculate():
    result = 42          # local
    return result

print(result)            # NameError, result सिर्फ़ calculate() के अंदर रहता है
```

Functions global variables को **read** कर सकते हैं (constants के लिए बढ़िया):

```python
TAX_RATE = 0.18
def add_tax(amount):
    return amount * (1 + TAX_RATE)
```

Function के अंदर और बाहर same name से **दो अलग variables** बनते हैं, global वाला change नहीं होता।

✅ **Best practice:** values को parameters से **अंदर** भेजें और results को `return` से **बाहर** निकालें। Functions के अंदर से global variables change न करें, इससे bugs ढूँढना बहुत मुश्किल हो जाता है।

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** `HOURS_PER_MONTH` या `VALID_ENVS` जैसी fixed settings को global constants बनाएँ, जिन्हें हर function read कर सके
- **GenAI:** `build_messages()` की हर call अपनी **अलग** local list बनाती है, इसलिए एक user की conversation दूसरे user की conversation में नहीं जा सकती

---

## 5. `*args` और `**kwargs`

▶️ Code: [`05_args_kwargs.py`](05_args_kwargs.py) · Run: `python lesson-08-functions\05_args_kwargs.py`

| Syntax | क्या collect करता है | किसमें |
|---|---|---|
| `*args` | कितने भी **positional** arguments | tuple |
| `**kwargs` | कितने भी **keyword** arguments | dict |

```python
def total_cost(*costs):
    return sum(costs)

total_cost(10, 20)          # 30
total_cost(5, 5, 5, 5)      # 20

def make_tags(**tags):
    return ", ".join(f"{k}={v}" for k, v in tags.items())

make_tags(env="prod", owner="team-a")    # 'env=prod, owner=team-a'
```

AI calls के लिए बहुत common है: fixed parameters के साथ "कोई भी extra settings":

```python
def ask_ai(question, model="small-model", **options):
    settings = {"model": model, **options}
    ...

ask_ai("Explain RAG", model="large-model", temperature=0.2, max_tokens=300)
```

उल्टी direction: `*` और `**` list या dict को arguments में **unpack** करते हैं:

```python
connect(*["db.internal", 5432])                         # connect("db.internal", 5432)
connect(**{"host": "cache.internal", "port": 6379})     # connect(host=..., port=...)
```

💡 `args` और `kwargs` names बस एक habit हैं। असली काम `*` और `**` करते हैं।

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** settings dict को सीधे function में pass करना: `create_server(**config)`
- **GenAI:** हर setting को function में list किए बिना कोई भी extra AI settings (`temperature`, `max_tokens`, `top_p`...) आगे भेजना

---

## 6. Type hints, functions as values, `lambda`

▶️ Code: [`06_more_function_tools.py`](06_more_function_tools.py) · Run: `python lesson-08-functions\06_more_function_tools.py`

**Type hints** बताते हैं कि कौन से types अंदर जाते हैं और कौन सा बाहर आता है:

```python
def monthly_cost(cost_per_hour: float, count: int = 1) -> float:
    return cost_per_hour * count * 730

def find_server(name: str, servers: list[str]) -> bool:
    return name in servers
```

ये code के run होने का तरीका नहीं बदलते, लेकिन code को document करते हैं और VS Code को mistakes पर warning देने देते हैं। `list | None` का मतलब है "एक list **या** `None`"।

**Functions values हैं**: आप एक function को दूसरे function में pass कर सकते हैं। आप `key=` के साथ यह पहले ही कर चुके हैं:

```python
sorted(servers, key=len)              # items compare करने के लिए len() use करो
max(costs, key=costs.get)             # Lesson 07
```

**`lambda`** बिना name का एक छोटा one-line function है: `lambda inputs: result`

```python
double = lambda x: x * 2
sorted(costs, key=lambda item: item[1], reverse=True)    # pairs को second value से sort करो
```

`lambda` सिर्फ़ छोटे, simple logic के लिए use करें, ज़्यादातर `key=` के साथ।

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud और GenAI:** professional Python code लगभग हर जगह type hints use करता है; AI SDKs पूरी तरह type-hinted होते हैं, इसलिए आपका editor सही parameters दिखा सकता है
- **GenAI:** `sorted(results, key=lambda r: r["score"], reverse=True)`: search results को score के हिसाब से rank करना

---

## 7. Real-world example: सब कुछ एक साथ

▶️ Code: [`07_real_world_example.py`](07_real_world_example.py) · Run: `python lesson-08-functions\07_real_world_example.py`

पाँच छोटे, reusable helpers, जैसे real projects organise होते हैं:

| Function | क्या करता है | Use हुआ |
|---|---|---|
| `monthly_cost(price, count=1)` | N servers की cost | default value, `return` |
| `health_status(cpu, warn=75, critical=90)` | OK / WARNING / CRITICAL | early `return` |
| `resource_name(env, app, kind)` | clean, valid resource name | validation |
| `build_messages(system, question, history=None)` | AI chat message list | optional parameter, dicts की list |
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

💡 इस file में दो new चीज़ें हैं:
- `raise ValueError(...)` environment invalid होने पर **program को error के साथ रोक देता है**। Errors को catch करना आप error-handling lesson में सीखेंगे।
- `history or []` का मतलब है *"`history` दिया गया है तो वही use करो, वरना empty list"*। Optional lists handle करने का यह safe तरीका है (`history=[]` क्यों नहीं लिखते, यह Common mistake 8 में देखें)।

---

## ⚠️ Common mistakes

### 1. Call करते समय brackets भूल जाना 🔴 (कोई error नहीं!)
```python
❌ print(show)
```
```
<function show at 0x7ff0ddb2b1a0>
```
```python
✅ print(show())
```

### 2. Define होने से पहले function call करना
```python
❌ say_hi()
def say_hi():
    print("hi")
```
```
NameError: name 'say_hi' is not defined
```
✅ पहले functions define करें (आम तौर पर file के top पर), फिर उन्हें call करें।

### 3. Argument missing होना
```python
❌ greet()
```
```
TypeError: greet() missing 1 required positional argument: 'name'
```
```python
✅ greet("Asha")
```

### 4. ज़्यादा arguments देना
```python
❌ greet("a", "b")
```
```
TypeError: greet() takes 1 positional argument but 2 were given
```

### 5. `return` की जगह `print` use करना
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
`return` के बिना function `None` वापस देता है।

### 6. Normal parameter से पहले default parameter
```python
❌ def f(a=1, b):
```
```
SyntaxError: parameter without a default follows parameter with a default
```
```python
✅ def f(b, a=1):
```

### 7. Function के अंदर global variable change करना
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

### 8. Default value के रूप में list 🔴 (कोई error नहीं, calls के बीच data leak!)
```python
❌ def add_item(item, items=[]):
    items.append(item)
    return items
print(add_item("a"))    # ['a']
print(add_item("b"))    # ['a', 'b']  ← "a" अभी भी है!
```
```python
✅ def add_item(item, items=None):
    items = items or []
    items.append(item)
    return items
```
Default list **एक बार** बनती है और हर call में share होती है। `None` use करें और अंदर new list बनाएँ।

### 9. Body में indentation missing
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
| Value return करना | `return cpu > 90` |
| कई values return करना | `return low, high` → `low, high = f()` |
| Default value | `def f(count=1):` |
| Keyword argument | `f(count=3)` |
| Local vs global | function के अंदर के variables अंदर ही रहते हैं |
| कितने भी positional args | `def f(*args):` |
| कितने भी keyword args | `def f(**kwargs):` |
| Call में unpack करना | `f(*my_list)`, `f(**my_dict)` |
| Type hints | `def f(x: int) -> str:` |
| lambda | `key=lambda item: item[1]` |

---

## 🏋️ Exercises

हर file `lesson-08-functions` folder के अंदर बनाएँ और run करें। पहले खुद try करें, फिर solution check करें।

### Exercise 1 — Greeting function 🟢 Easy
`ex1_greet.py` बनाएँ। `greet(name, greeting="Hello")` लिखें जो greeting text **return** करे। इसे तीन तरीकों से call करें और print करें:
```
Hello, Alex!
Namaste, Asha!
Good morning, Ravi!
```
(तीसरी call में keyword arguments अलग order में use करें: `greet(greeting=..., name=...)`।)

✅ Solution: [`solutions/ex1_greet.py`](solutions/ex1_greet.py)

### Exercise 2 — Temperature functions 🟢 Easy
`ex2_temperature.py` बनाएँ जिसमें दो functions हों: `c_to_f(celsius)` और `f_to_c(fahrenheit)`। `[0, 25, 36.6, 100]` पर loop चलाएँ और print करें:
```
    0°C =   32.0°F
   25°C =   77.0°F
 36.6°C =   97.9°F
  100°C =  212.0°F
98.6°F = 37.0°C
```
✅ Solution: [`solutions/ex2_temperature.py`](solutions/ex2_temperature.py)

### Exercise 3 — Cloud cost calculator 🟡 Medium
`ex3_cost_calculator.py` बनाएँ जिसमें `HOURS_PER_MONTH = 730` और दो functions हों:
- `server_cost(cost_per_hour, count=1)` → monthly और yearly **दोनों** costs return करे
- `apply_discount(amount, percent=0)` → discount के बाद का amount return करे

`0.0416` per hour और 3 servers के लिए print करें:
```
Monthly : $91.10
Yearly  : $1,093.25
Yearly with 20% discount: $874.60
Single server monthly   : $30.37
```
✅ Solution: [`solutions/ex3_cost_calculator.py`](solutions/ex3_cost_calculator.py)

### Exercise 4 — Config validator 🟡 Medium
`ex4_validators.py` बनाएँ जिसमें ये हों:
- `is_valid_env(env)` → `True` अगर यह dev, staging या prod है (spaces और case ignore करें)
- `is_valid_port(port_text)` → `True` अगर यह 1 से 65535 के बीच का whole number है
- `validate_config(config)` → **error messages की list** return करे (empty list = valid)। Check करें कि `app`, `env` और `port` मौजूद हैं, और env और port valid हैं।

इससे test करें:
```python
configs = [
    {"app": "payments", "env": "prod", "port": "8080"},
    {"app": "search", "env": "qa", "port": "99999"},
    {"env": "dev", "port": "abc"},
]
```
Print करें:
```
payments   OK
search     INVALID: invalid env 'qa'; invalid port '99999'
<no name>  INVALID: missing 'app'; invalid port 'abc'
```
💡 Hint: `is_valid_port` में `and` के साथ **पहले** `isdigit()` check करें। Short-circuiting की वजह से `int()` सिर्फ़ valid text पर run होगा।

✅ Solution: [`solutions/ex4_validators.py`](solutions/ex4_validators.py)

### Exercise 5 — AI prompt builder 🔴 Hard
`ex5_prompt_builder.py` बनाएँ जिसमें तीन functions हों:
- `estimate_tokens(text)` → लगभग 4 characters per token (कम से कम 1)
- `build_context(chunks, max_chunks=2)` → पहले `max_chunks` chunks को जोड़े, हर chunk अपनी line में `- ` से start हो
- `build_messages(question, chunks, history=None, max_chunks=2, **settings)` → एक dict return करे जिसमें `"messages"` list हो (context वाला system message, कोई history, फिर user का question) **और** हर extra setting

इससे test करें:
```python
chunks = [
    "Pods restart when they run out of memory.",
    "Use kubectl describe pod to see restart reasons.",
    "Kubernetes was first released in 2014.",
]
request = build_messages("Why does my pod keep restarting?", chunks,
                         max_chunks=2, model="small-model", temperature=0.2)
```
Print करें:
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
💡 Real **RAG** request ऐसे ही बनती है: सबसे अच्छे chunks context की तरह system message में जाते हैं, और AI को बताया जाता है कि सिर्फ़ उन्हीं से answer दे।

✅ Solution: [`solutions/ex5_prompt_builder.py`](solutions/ex5_prompt_builder.py)

---

➡️ **Next:** Lesson 09 — Project #1: Cloud Cost Estimator CLI (Lessons 01–08 का सब कुछ एक program में)
