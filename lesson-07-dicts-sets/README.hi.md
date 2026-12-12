# Lesson 07 — Dictionaries और Sets: Labels के साथ data

🌐 [English](README.md) | **हिंदी**

🎯 **Interview prep:** इस lesson के [Interview questions और answers](interview-questions.hi.md)

List values को **position** से याद रखती है: `server[0]`, `server[1]`... लेकिन position 2 पर क्या था, region या CPU? **Dictionary** values को **labels** के साथ store करती है: `server["region"]`, `server["cpu"]`। लगभग सारा real data ऐसा ही दिखता है: cloud settings, API responses, और AI model को भेजा गया हर message। आप **sets** भी सीखेंगे, जो सिर्फ़ unique values रखते हैं।

हर topic की अपनी अलग file है। इन्हें order में एक-एक करके run करें:

| # | Topic | File |
|---|---|---|
| 1 | Dictionaries बनाना | [`01_creating_dicts.py`](01_creating_dicts.py) |
| 2 | Add, change और remove करना | [`02_changing_dicts.py`](02_changing_dicts.py) |
| 3 | Looping और counting | [`03_looping_dicts.py`](03_looping_dicts.py) |
| 4 | Nested data (dicts की lists) | [`04_nested_data.py`](04_nested_data.py) |
| 5 | Sets | [`05_sets.py`](05_sets.py) |
| 6 | Useful dict tools | [`06_dict_tools.py`](06_dict_tools.py) |
| 7 | Real-world example | [`07_real_world_example.py`](07_real_world_example.py) |

```powershell
python lesson-07-dicts-sets\01_creating_dicts.py
```
हर file run करने के बाद नीचे उसका section पढ़ें और output को code से match करें।

---

## 1. Dictionaries बनाना

▶️ Code: [`01_creating_dicts.py`](01_creating_dicts.py) · Run: `python lesson-07-dicts-sets\01_creating_dicts.py`

**Dictionary** (`dict`) **key: value** pairs store करती है। Curly brackets `{ }` use करें:

```python
server = {
    "name": "web-1",
    "region": "ap-south-1",
    "cpu": 72.5,
    "running": True,
}
```

Value को उसकी **key** से निकालें (position से नहीं):

```python
server["name"]     # 'web-1'
server["cpu"]      # 72.5
```

`get()` **safe** तरीका है: key missing हो तो error की जगह `None` या default value देता है:

```python
server.get("owner")               # None
server.get("owner", "unknown")    # 'unknown'
```

| Rule | Example |
|---|---|
| Keys **unique** होनी चाहिए | दो `"name"` keys → last वाली जीतती है |
| Keys **case-sensitive** हैं | `"name"` और `"Name"` अलग हैं |
| Keys आम तौर पर strings होती हैं | `"region"`, `"cpu"` |
| Values **कुछ भी** हो सकती हैं | text, numbers, `True`, lists, यहाँ तक कि दूसरी dicts भी |

Empty dict `{}` है, और `len(server)` pairs count करता है (`4`)।

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** server की details (`name`, `region`, `status`), app settings (`port`, `log_level`), resource **tags** (`{"owner": "team-a", "env": "prod"}`)
- **GenAI:** AI chat API को भेजा गया हर message एक dict है: `{"role": "user", "content": "Hello"}`
- **GenAI:** AI call की settings: `{"model": "...", "max_tokens": 500, "temperature": 0.7}`

---

## 2. Add, change और remove करना

▶️ Code: [`02_changing_dicts.py`](02_changing_dicts.py) · Run: `python lesson-07-dicts-sets\02_changing_dicts.py`

| Task | Code |
|---|---|
| New key add करना | `server["region"] = "ap-south-1"` |
| Value change करना | `server["cpu"] = 88.0` (same syntax, key पहले से है तो replace हो जाती है) |
| कई keys add / change करना | `server.update({"cpu": 91.0, "env": "prod"})` |
| Key है या नहीं? | `"env" in server` → `True` |
| Remove करके value लेना | `value = server.pop("env")` |
| Remove करना | `del server["region"]` |

`|` से दो dicts को एक new dict में **merge** करें। दोनों में same key हो तो **right side जीतती है**:

```python
defaults = {"replicas": 1, "log_level": "INFO"}
overrides = {"replicas": 3}
config = defaults | overrides    # {'replicas': 3, 'log_level': 'INFO'}
```

💡 `in` **keys** check करता है, values नहीं।

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** default settings से start करें, फिर उनके ऊपर production की settings apply करें: `DEFAULTS | PROD_OVERRIDES`
- **Cloud:** resource में tag add करना: `tags["owner"] = "platform-team"`
- **GenAI:** defaults को छुए बिना एक AI call के लिए एक setting change करना: `params | {"temperature": 0}`

---

## 3. Looping और counting

▶️ Code: [`03_looping_dicts.py`](03_looping_dicts.py) · Run: `python lesson-07-dicts-sets\03_looping_dicts.py`

| Method | क्या देता है | Example result |
|---|---|---|
| `costs.keys()` | keys | `['ec2', 's3', 'rds']` |
| `costs.values()` | values | `[310.5, 45.2, 198.0]` |
| `costs.items()` | (key, value) pairs | `[('ec2', 310.5), ...]` |

सबसे common loop, keys **और** values एक साथ:

```python
for service, cost in costs.items():
    print(f"{service}: ${cost}")
```

Plain `for x in costs:` से सिर्फ़ **keys** मिलती हैं।

**Dictionary से counting**: यह pattern आप हमेशा use करेंगे:

```python
counts = {}
for level in levels:
    counts[level] = counts.get(level, 0) + 1    # key new है तो 0 से start
# {'INFO': 2, 'ERROR': 3, 'WARNING': 1}
```

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** हर service की cost report print करना; `sum(costs.values())` से total निकालना
- **Cloud:** हर level की log lines, हर status code की requests, हर region के servers count करना
- **GenAI:** हर role ने कितने messages भेजे, या हर user ने कितने tokens use किए, यह count करना

---

## 4. Nested data (dicts की lists)

▶️ Code: [`04_nested_data.py`](04_nested_data.py) · Run: `python lesson-07-dicts-sets\04_nested_data.py`

Real data में lists और dicts mix होते हैं। इसे **left से right**, एक-एक step पढ़ें:

**Dicts की list**: एक table जैसी, जहाँ हर dict एक row है:
```python
servers = [
    {"name": "web-1", "cpu": 45},
    {"name": "web-2", "cpu": 93},
]
servers[1]["name"]       # item 1 → key "name" → 'web-2'
```

**अंदर list वाली dict:**
```python
team = {"name": "platform", "members": ["Asha", "Ravi"]}
team["members"][0]       # 'Asha'
```

**Dict के अंदर dicts**: groups में settings:
```python
config = {"database": {"host": "db.internal", "port": 5432}}
config["database"]["host"]    # 'db.internal'
```

**AI chat APIs का format**: message dicts की list:
```python
messages = [
    {"role": "system", "content": "You are a helpful cloud assistant."},
    {"role": "user", "content": "Why is my server slow?"},
]
messages.append({"role": "assistant", "content": "Check CPU and memory first."})
```

| Role | कौन |
|---|---|
| `system` | instructions जो set करती हैं कि AI को कैसे behave करना है |
| `user` | person के messages |
| `assistant` | AI के replies |

💡 यह nested shape बिल्कुल **JSON** जैसा दिखता है, वह text format जो लगभग हर web API और cloud service use करती है। JSON files पढ़ना और लिखना आप आगे के lesson में सीखेंगे।

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** cloud API से आई servers की list; sections वाली config file (`app`, `database`)
- **GenAI:** ऊपर वाली `messages` list हर call पर AI को भेजी जाती है; AI का response nested dicts में आता है, जैसे `response["usage"]["output_tokens"]`

---

## 5. Sets

▶️ Code: [`05_sets.py`](05_sets.py) · Run: `python lesson-07-dicts-sets\05_sets.py`

**Set** **unique** values store करता है, **बिना order** के। सिर्फ़ values के साथ curly brackets use करें:

```python
regions = {"ap-south-1", "us-east-1", "ap-south-1"}
print(len(regions))    # 2, duplicate हट गया
```

List से duplicates हटाने का सबसे fast तरीका:
```python
sorted(set(["prod", "web", "prod", "api"]))    # ['api', 'prod', 'web']
```

| Task | Code |
|---|---|
| Add | `tags.add("db")` |
| Remove (missing हो तो error नहीं) | `tags.discard("web")` |
| Remove (missing हो तो error) | `tags.remove("web")` |
| Check | `"prod" in tags`, millions of items पर भी बहुत fast |

**Set maths:**

| Operation | Symbol | Meaning | `{"python","nginx","redis"}` vs `{"python","postgres","redis"}` |
|---|---|---|---|
| Union | `a \| b` | **किसी भी** एक में | सारे 4 |
| Intersection | `a & b` | **दोनों** में | `python`, `redis` |
| Difference | `a - b` | `a` में है, `b` में **नहीं** | `nginx` |

⚠️ `{}` एक empty **dict** है। Empty set `set()` है।

⚠️ Sets का कोई order नहीं होता, इसलिए हर बार code run करने पर print का order बदल सकता है। Stable order चाहिए तो `sorted()` use करें।

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** **missing** required tags ढूँढना: `REQUIRED_TAGS - set(resource_tags)`
- **Cloud:** दो servers के installed packages compare करना; दो lists के बीच कौन से servers add या remove हुए, यह ढूँढना
- **GenAI:** AI को भेजने से पहले duplicate documents हटाना; कोई word blocked words के set में है या नहीं, यह check करना

---

## 6. Useful dict tools

▶️ Code: [`06_dict_tools.py`](06_dict_tools.py) · Run: `python lesson-07-dicts-sets\06_dict_tools.py`

`zip` से **दो lists से dict बनाना**:
```python
cpu_by_server = dict(zip(["web-1", "web-2", "db-1"], [45, 93, 78]))
```

**Dict comprehension**: एक line में dict बनाना:
```python
busy = {name: cpu for name, cpu in cpu_by_server.items() if cpu > 50}
```

**सबसे बड़ी value वाली key ढूँढना:**
```python
max(cpu_by_server, key=cpu_by_server.get)    # 'web-2'
```

**Keys को उनकी values के हिसाब से sort करना** (सबसे बड़ी पहले):
```python
sorted(cpu_by_server, key=cpu_by_server.get, reverse=True)    # ['web-2', 'db-1', 'web-1']
```
💡 `key=cpu_by_server.get` Python को बताता है: *"keys को उनकी values से compare करो"*।

**Copy:** `=` dict को copy **नहीं** करता (lists वाला same trap)। `.copy()` use करें।

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** सबसे महंगी service या सबसे busy server ढूँढना; regions को cost के हिसाब से rank करना
- **GenAI:** documents को उनके relevance score के हिसाब से rank करना: `sorted(scores, key=scores.get, reverse=True)[:3]`

---

## 7. Real-world example: सब कुछ एक साथ

▶️ Code: [`07_real_world_example.py`](07_real_world_example.py) · Run: `python lesson-07-dicts-sets\07_real_world_example.py`

| Task | Use हुए tools |
|---|---|
| Server inventory से हर region की total cost | dicts की list, `get()` से counting |
| Missing required tags check करना | set difference `-` |
| Default settings + production overrides | dict merge `\|`, `items()` |
| AI chat conversation बनाना, हर role के messages count करना | message dicts की list, counting |
| System message + last 2 messages रखना | dicts वाली list की slicing |
| Nested AI response से token usage पढ़ना | nested access `["usage"]["input_tokens"]` |

Output:
```
Cost by region: {'ap-south-1': 202.5, 'us-east-1': 62.5}
Busy servers: ['web-2']

Missing tags: ['cost-center']

  replicas = 3
  log_level = WARNING
  region = ap-south-1

Messages per role: {'system': 1, 'user': 2, 'assistant': 1}
Sent to AI:
  system: You are a concise cloud expert.
  assistant: It may be running out of memory.
  user: How do I check that?
Answer: Run kubectl describe pod. (tokens used: 61)
```

💡 Real AI apps conversation लंबी होने पर **system message** (AI की instructions) रखते हैं और पुराने messages हटा देते हैं। `[messages[0]] + messages[-2:]` बिल्कुल यही करता है।

---

## ⚠️ Common mistakes

### 1. ऐसी key पढ़ना जो exist नहीं करती
```python
❌ server = {"name": "web-1"}
print(server["owner"])
```
```
KeyError: 'owner'
```
```python
✅ print(server.get("owner", "unknown"))
```

### 2. Key में गलत letter case
```python
❌ print(server["Name"])
```
```
KeyError: 'Name'
```
```python
✅ print(server["name"])
```

### 3. List को key बनाना
```python
❌ d = {["a"]: 1}
```
```
TypeError: unhashable type: 'list'
```
```python
✅ d = {("a",): 1}     # tuple काम करता है, क्योंकि वह change नहीं हो सकता
```
Keys ऐसी values होनी चाहिए जो change न हो सकें: strings, numbers या tuples।

### 4. Dict पर loop चलाते समय keys remove करना
```python
❌ for k in d:
    if k == "a":
        del d[k]
```
```
RuntimeError: dictionary changed size during iteration
```
```python
✅ d = {k: v for k, v in d.items() if k != "a"}
```

### 5. Set पर index use करना
```python
❌ regions = {"ap-south-1", "us-east-1"}
print(regions[0])
```
```
TypeError: 'set' object is not subscriptable
```
```python
✅ print(sorted(regions)[0])     # पहले sorted list में बदलें
```

### 6. Set में missing item पर `remove()`
```python
❌ tags.remove("z")
```
```
KeyError: 'z'
```
```python
✅ tags.discard("z")     # कोई error नहीं
```

### 7. `{}` dict है, set नहीं
```python
❌ tags = {}
tags.add("prod")
```
```
AttributeError: 'dict' object has no attribute 'add'
```
```python
✅ tags = set()
tags.add("prod")
```

### 8. Duplicate keys 🔴 (कोई error नहीं, data खो गया!)
```python
❌ d = {"env": "dev", "env": "prod"}
print(d)     # {'env': 'prod'}, "dev" चुपचाप गायब हो गया
```
हर key सिर्फ़ एक बार आ सकती है, last value जीतती है। Copy-paste करते समय अपनी keys check करें।

### 9. Loop से सिर्फ़ keys मिलती हैं 🔴 (कोई error नहीं, values missing!)
```python
❌ for x in costs:
    print(x)          # ec2, s3, costs नहीं!
```
```python
✅ for service, cost in costs.items():
    print(service, cost)
```

---

## Quick recap

| Concept | Example |
|---|---|
| Dict बनाना | `server = {"name": "web-1", "cpu": 72.5}` |
| Value लेना | `server["name"]`, `server.get("owner", "unknown")` |
| Add / change | `server["env"] = "prod"`, `server.update({...})` |
| Key है? | `"env" in server` |
| Remove | `server.pop("env")`, `del server["env"]` |
| Merge | `defaults \| overrides` |
| Loop | `for key, value in d.items():` |
| Count | `counts[x] = counts.get(x, 0) + 1` |
| Nested | `servers[0]["name"]`, `config["db"]["host"]` |
| Set बनाना | `{"a", "b"}`, `set(my_list)`, empty: `set()` |
| Set maths | `a \| b`, `a & b`, `a - b` |
| Max value वाली key | `max(d, key=d.get)` |
| Dict comprehension | `{k: v for k, v in d.items() if v > 50}` |

---

## 🏋️ Exercises

हर file `lesson-07-dicts-sets` folder के अंदर बनाएँ और run करें। पहले खुद try करें, फिर solution check करें।

### Exercise 1 — Student profile 🟢 Easy
`ex1_student_profile.py` बनाएँ जिसमें `student = {"name": "Alex", "age": 21, "course": "Python"}` हो।
Age को 22 करें, `"city": "Pune"` add करें, और `"email"` को `"not provided"` default के साथ safely निकालें। Print करें:
```
name   : Alex
age    : 22
course : Python
city   : Pune
email  : not provided
Fields : 4
```
✅ Solution: [`solutions/ex1_student_profile.py`](solutions/ex1_student_profile.py)

### Exercise 2 — Unique और shared tags 🟢 Easy
`ex2_unique_tags.py` बनाएँ जिसमें ये हों:
```python
server_a_tags = ["prod", "web", "nginx", "prod", "public", "web"]
server_b_tags = ["prod", "db", "postgres", "private", "db"]
```
Sets use करके print करें:
```
Server A unique tags : ['nginx', 'prod', 'public', 'web'] (4)
Server B unique tags : ['db', 'postgres', 'private', 'prod'] (4)
Shared tags          : ['prod']
Only on A            : ['nginx', 'public', 'web']
All tags             : ['db', 'nginx', 'postgres', 'private', 'prod', 'public', 'web']
```
✅ Solution: [`solutions/ex2_unique_tags.py`](solutions/ex2_unique_tags.py)

### Exercise 3 — Log level counter 🟡 Medium
`ex3_log_level_counter.py` बनाएँ जिसमें यह हो:
```python
logs = [
    "10:00:01 INFO server started",
    "10:00:04 ERROR database timeout",
    "10:00:07 INFO request ok",
    "10:00:09 WARNING slow response",
    "10:00:12 ERROR disk full",
    "10:00:15 ERROR database timeout",
    "10:00:20 INFO request ok",
    "10:00:25 ERROR disk full",
]
```
Dict से हर level count करें, उन्हें सबसे ज़्यादा से सबसे कम के order में print करें, और सबसे common level print करें:
```
Counts: {'INFO': 3, 'ERROR': 4, 'WARNING': 1}
ERROR    4
INFO     3
WARNING  1
Most common: ERROR
```
✅ Solution: [`solutions/ex3_log_level_counter.py`](solutions/ex3_log_level_counter.py)

### Exercise 4 — Tag compliance report 🟡 Medium
`ex4_tag_compliance.py` बनाएँ जिसमें ये हों:
```python
REQUIRED_TAGS = {"owner", "env", "cost-center"}
resources = [
    {"id": "i-001", "tags": {"owner": "team-a", "env": "prod", "cost-center": "cc-10"}},
    {"id": "i-002", "tags": {"owner": "team-b"}},
    {"id": "bucket-logs", "tags": {"env": "dev", "cost-center": "cc-20"}},
]
```
हर resource के लिए missing tags (sorted) ढूँढें और compliant resources count करें। Print करें:
```
i-001        OK
i-002        MISSING: cost-center, env
bucket-logs  MISSING: owner
Compliant: 1/3
```
💡 Hint: `set(r["tags"])` आपको tag **keys** का set देता है।

✅ Solution: [`solutions/ex4_tag_compliance.py`](solutions/ex4_tag_compliance.py)

### Exercise 5 — AI chat message manager 🔴 Hard
`ex5_chat_messages.py` बनाएँ। इससे start करें:
```python
MAX_RECENT = 2
messages = [{"role": "system", "content": "You are a helpful DevOps assistant."}]
conversation = [
    ("user", "How do I scale my app?"),
    ("assistant", "Increase the number of replicas."),
    ("user", "Can it scale automatically?"),
    ("assistant", "Yes, use a horizontal autoscaler."),
]
```
1. `conversation` पर loop चलाएँ और हर item को `role` और `content` वाली dict बनाकर `messages` में append करें
2. हर role ने कितने **words** लिखे, यह count करें
3. System message + last `MAX_RECENT` messages रखें
4. **Set comprehension** (`{... for ...}`) से पता करें कि trimmed list में कौन से roles हैं

Print करें:
```
Total messages : 5
Words per role : {'system': 6, 'user': 10, 'assistant': 10}
Trimmed to     : 3 messages
Roles in trim  : ['assistant', 'system', 'user']
Prompt:
[system] You are a helpful DevOps assistant.
[user] Can it scale automatically?
[assistant] Yes, use a horizontal autoscaler.
```
✅ Solution: [`solutions/ex5_chat_messages.py`](solutions/ex5_chat_messages.py)

---

➡️ **Next:** Lesson 08 — Functions: reusable code लिखना
