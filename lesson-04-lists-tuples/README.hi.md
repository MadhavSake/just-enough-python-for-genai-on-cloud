# Lesson 04 — Lists और Tuples: कई values store करना

🌐 [English](README.md) | **हिंदी**

🎯 **Interview prep:** इस lesson के [Interview questions और answers](interview-questions.hi.md)

अब तक एक variable में एक value थी। Real काम में आप **कई** values एक साथ handle करते हैं: servers की list, monthly costs की list, AI को भेजे गए chat messages की list। इस lesson में आप सीखेंगे कि values के group को कैसे store, change और analyse करते हैं।

हर topic की अपनी अलग file है। इन्हें order में एक-एक करके run करें:

| # | Topic | File |
|---|---|---|
| 1 | Creating lists | [`01_creating_lists.py`](01_creating_lists.py) |
| 2 | Indexing, slicing & changing items | [`02_indexing_slicing.py`](02_indexing_slicing.py) |
| 3 | Adding & removing items | [`03_adding_removing.py`](03_adding_removing.py) |
| 4 | Useful list tools | [`04_list_tools.py`](04_list_tools.py) |
| 5 | Copying lists (एक common trap) | [`05_copying_lists.py`](05_copying_lists.py) |
| 6 | Tuples | [`06_tuples.py`](06_tuples.py) |
| 7 | Real-world example | [`07_real_world_example.py`](07_real_world_example.py) |

```powershell
python lesson-04-lists-tuples\01_creating_lists.py
```
हर file run करने के बाद नीचे उसका section पढ़ें और output को code से match करें।

---

## 1. Lists बनाना

▶️ Code: [`01_creating_lists.py`](01_creating_lists.py) · Run: `python lesson-04-lists-tuples\01_creating_lists.py`

**List** एक variable में कई values **order में** store करती है। Square brackets `[ ]` use करें और items को commas से अलग करें:

```python
regions = ["ap-south-1", "us-east-1", "eu-west-1"]
ports = [22, 80, 443]
```

List में अलग-अलग types हो सकते हैं, लेकिन आम तौर पर एक list में एक ही type रखते हैं:

```python
mixed = ["web-1", 2, 4.5, True]
```

**Empty list** तब useful है जब items बाद में add करने हों:

```python
servers = []
```

`len()` बताता है कि list में कितने items हैं:

```python
len(regions)    # 3
len(servers)    # 0
```

Lesson 03 का `split()` याद है? वह भी एक list देता है:

```python
"prod,web,api".split(",")    # ['prod', 'web', 'api']
```

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** server IDs, regions, open ports, किसी folder की file names, किसी resource के tags की list
- **GenAI:** search करने वाले documents की list, chat messages की list, "stop words" की list जो AI को बताती है कि लिखना कहाँ रोकना है

---

## 2. Indexing, slicing और items change करना

▶️ Code: [`02_indexing_slicing.py`](02_indexing_slicing.py) · Run: `python lesson-04-lists-tuples\02_indexing_slicing.py`

Indexing और slicing **बिल्कुल strings जैसे** काम करते हैं (Lesson 03):

```python
servers = ["web-1", "web-2", "db-1", "cache-1", "queue-1"]
servers[0]       # 'web-1'
servers[-1]      # 'queue-1'
servers[1:3]     # ['web-2', 'db-1']
servers[-2:]     # ['cache-1', 'queue-1']
```

**Strings से सबसे बड़ा difference:** lists **mutable** हैं, यानी इन्हें change **कर सकते** हैं:

```python
servers[0] = "web-1-new"
# ['web-1-new', 'web-2', 'db-1', 'cache-1', 'queue-1']
```

List के अंदर दूसरी lists भी हो सकती हैं (**nested list**)। दो indexes use करें, पहले row, फिर item:

```python
matrix = [[1, 2, 3], [4, 5, 6]]
matrix[1]       # [4, 5, 6]
matrix[1][2]    # 6
```

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** first या last server, last 3 log lines (`logs[-3:]`) निकालना, या किसी change के बाद एक value replace करना
- **GenAI:** AI को सिर्फ़ recent messages भेजना: `chat_history[-5:]` (AI models की size limit होती है, इसलिए पुराने messages अक्सर हटा दिए जाते हैं)
- **GenAI:** AI search के results अक्सर nested lists में आते हैं

---

## 3. Items add और remove करना

▶️ Code: [`03_adding_removing.py`](03_adding_removing.py) · Run: `python lesson-04-lists-tuples\03_adding_removing.py`

| Method | क्या करता है | Example |
|---|---|---|
| `append(item)` | End में **एक** item add करता है | `servers.append("cache-1")` |
| `insert(pos, item)` | किसी position पर add करता है | `servers.insert(1, "web-2")` |
| `extend(list)` | End में **कई** items add करता है | `servers.extend(["q-1", "q-2"])` |
| `remove(value)` | **Value** से remove करता है (first match) | `servers.remove("web-2")` |
| `pop()` | **Last** item remove करके वापस देता है | `last = servers.pop()` |
| `pop(pos)` | **Position** से remove करके वापस देता है | `first = servers.pop(0)` |
| `del list[pos]` | Position से delete करता है (कुछ वापस नहीं देता) | `del servers[0]` |
| `clear()` | सब कुछ remove करता है | `servers.clear()` |

💡 ये methods **list को खुद change करते हैं**। String methods की तरह result store करने की ज़रूरत नहीं।

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** नया server start हो तो inventory में `append` करें, shut down हो तो `remove` करें
- **Cloud:** simple task queue: `append` से jobs add करें, `pop(0)` से अगली job लें
- **GenAI:** जब भी user या AI कुछ कहे, उसे chat history में `append` करें

---

## 4. Useful list tools

▶️ Code: [`04_list_tools.py`](04_list_tools.py) · Run: `python lesson-04-lists-tuples\04_list_tools.py`

**Number lists पर math:**

| Tool | Example (`costs = [120.5, 80.0, 310.25, 45.0, 80.0]`) | Result |
|---|---|---|
| `len()` | `len(costs)` | `5` |
| `sum()` | `sum(costs)` | `635.75` |
| `min()` / `max()` | `min(costs)`, `max(costs)` | `45.0`, `310.25` |
| Average | `sum(costs) / len(costs)` | `127.15` |

**Search करना:**

| Tool | Example | Result |
|---|---|---|
| `in` | `80.0 in costs` | `True` |
| `count()` | `costs.count(80.0)` | `2` |
| `index()` | `costs.index(310.25)` | `2` (first match की position) |

**Sorting के दो तरीके:**

| Tool | Original change होती है? | क्या देता है |
|---|---|---|
| `sorted(costs)` | ❌ नहीं | एक **new** sorted list |
| `costs.sort()` | ✅ हाँ | कुछ नहीं (`None`) |

सबसे बड़ा पहले चाहिए तो `reverse=True` लगाएँ: `sorted(costs, reverse=True)`।

**Top 3 सबसे बड़ी values**: पहले बड़े से छोटे में sort करें, फिर slice करें:

```python
sorted(costs, reverse=True)[:3]    # [310.25, 120.5, 80.0]
```

**Strings की lists** alphabetically sort होती हैं, और `join()` उन्हें एक string बना देता है:

```python
", ".join(sorted(["db-1", "api-1", "web-1"]))    # 'api-1, db-1, web-1'
```

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** total, average और highest monthly cost; 3 सबसे महंगे servers; port open है या नहीं: `443 in open_ports`
- **Cloud:** report में server names की clean, sorted list print करना
- **GenAI (RAG):** search हर document का relevance score देती है, सबसे अच्छे रखें: `sorted(scores, reverse=True)[:3]`

---

## 5. Lists copy करना (एक common trap)

▶️ Code: [`05_copying_lists.py`](05_copying_lists.py) · Run: `python lesson-04-lists-tuples\05_copying_lists.py`

`=` list को copy **नहीं** करता। दोनों names **same** list को point करते हैं, इसलिए एक को change करने पर दूसरा भी change होता है:

```python
original = ["web-1", "web-2"]
same_list = original
same_list.append("web-3")
print(original)    # ['web-1', 'web-2', 'web-3']  ← यह भी change हो गई!
```

Real copy बनाने के लिए `.copy()` use करें:

```python
real_copy = original.copy()    # ये भी काम करते हैं: original[:] या list(original)
```

`+` lists को जोड़कर **new** list बनाता है, और `*` list को repeat करता है:

```python
["web-1", "web-2"] + ["db-1"]    # ['web-1', 'web-2', 'db-1']
[0] * 5                          # [0, 0, 0, 0, 0]
```

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** server list की "before" copy रखें, working list change करें, फिर दोनों compare करके देखें कि क्या बदला
- **GenAI:** हर user की chat default instructions की list की copy से start करें, ताकि एक user के messages दूसरे user की chat में न जाएँ

---

## 6. Tuples

▶️ Code: [`06_tuples.py`](06_tuples.py) · Run: `python lesson-04-lists-tuples\06_tuples.py`

**Tuple** list जैसा ही है, लेकिन इसे **change नहीं कर सकते** (immutable)। Round brackets `( )` use करें:

```python
location = ("ap-south-1", "Mumbai")
location[0]     # 'ap-south-1'
```

| | List | Tuple |
|---|---|---|
| Brackets | `[ ]` | `( )` |
| Change हो सकता है? | ✅ हाँ | ❌ नहीं |
| किसके लिए use करें | values जो बढ़ती या बदलती हैं | fixed values जो साथ में belong करती हैं |

**Unpacking** हर item को उसके अपने variable में डाल देता है:

```python
region, city = location
```

⚠️ **एक** item वाले tuple में comma ज़रूरी है: `("prod",)` tuple है, लेकिन `("prod")` सिर्फ़ एक string है।

ज़रूरत हो तो `list()` और `tuple()` से convert करें:

```python
envs_list = list(("dev", "staging", "prod"))
```

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** fixed settings जो गलती से भी change नहीं होनी चाहिए: `VALID_ENVS = ("dev", "staging", "prod")`
- **Cloud:** values जो साथ में belong करती हैं: `(region, zone)`, `(host, port)`
- **GenAI:** कोई AI library एक साथ कई values tuple में return कर सकती है, जिन्हें आप unpack करते हैं: `answer, tokens_used = result`

---

## 7. Real-world example: सब कुछ एक साथ

▶️ Code: [`07_real_world_example.py`](07_real_world_example.py) · Run: `python lesson-04-lists-tuples\07_real_world_example.py`

| Task | Use हुए tools |
|---|---|
| Servers add और remove करना, sorted inventory print करना | `append`, `remove`, `sorted`, `join`, `in` |
| Monthly cost report: total, average, सबसे महंगा month | tuple, `sum`, `max`, `index`, slicing |
| AI chat history बनाना और सिर्फ़ last 2 messages भेजना | `append`, `[-1]`, `[-2:]`, `"\n".join()` |
| Top 3 search results रखना (RAG) | `sorted(..., reverse=True)[:3]` |
| देखना कि embedding बस numbers की list है | `len()` |

Output:
```
Running servers (3): cache-1, db-1, web-1
Is db-1 running? True
Total: $2,991.45 | Average: $498.57
Most expensive month: Nov ($610.20)
Last 3 months: [480.0, 610.2, 575.0]
Messages so far: 3
Last message: User: CPU is at 95%.
Prompt sent to AI:
AI: Check CPU usage and disk space first.
User: CPU is at 95%.
Top 3 scores: [0.91, 0.88, 0.67]
Embedding has 4 numbers
```

💡 **Embedding** वह तरीका है जिससे AI text को numbers में बदलता है, ताकि similar meaning वाले text ढूँढ सके। यह बस floats की एक (बहुत लंबी) list है। GenAI lessons में आप इन्हें use करेंगे।

---

## ⚠️ Common mistakes

### 1. Index out of range
```python
❌ servers = ["web-1", "web-2"]
print(servers[5])
```
```
IndexError: list index out of range
```
```python
✅ print(servers[-1])     # last item, किसी भी length के लिए काम करता है
```

### 2. ऐसी value remove करना जो list में नहीं है
```python
❌ servers.remove("db-9")
```
```
ValueError: list.remove(x): x not in list
```
```python
✅ पहले check करें: "db-9" in servers
```
Remove करने से पहले `if` से check करना आप Lesson 05 में सीखेंगे।

### 3. `.sort()` का result store करना 🔴 (कोई error नहीं!)
```python
❌ costs = [3, 1, 2].sort()
print(costs)     # None
```
```python
✅ costs = sorted([3, 1, 2])
print(costs)     # [1, 2, 3]
```
`.sort()` list को change करता है और **कुछ भी** return नहीं करता (`None`)। Result चाहिए तो `sorted()` use करें।

### 4. `extend` की जगह `append` 🔴 (कोई error नहीं!)
```python
❌ servers = ["web-1"]
servers.append(["web-2", "web-3"])
print(servers)     # ['web-1', ['web-2', 'web-3']]
```
```python
✅ servers.extend(["web-2", "web-3"])
print(servers)     # ['web-1', 'web-2', 'web-3']
```
`append` पूरी list को **एक** item की तरह add करता है।

### 5. यह सोचना कि `=` copy बनाता है 🔴 (कोई error नहीं!)
```python
❌ backup = servers
servers.clear()
print(backup)     # []  ← backup भी चला गया!
```
```python
✅ backup = servers.copy()
```

### 6. Tuple को change करने की कोशिश
```python
❌ location = ("ap-south-1", "Mumbai")
location[0] = "us-east-1"
```
```
TypeError: 'tuple' object does not support item assignment
```
```python
✅ location = ("us-east-1", "Virginia")     # new tuple बनाएँ
```

### 7. Unpacking में variables की गलत count
```python
❌ a, b = ("x", "y", "z")
```
```
ValueError: too many values to unpack (expected 2)
```
```python
✅ a, b, c = ("x", "y", "z")
```

### 8. Text में stored numbers पर `sum()`
```python
❌ print(sum(["10", "20"]))
```
```
TypeError: unsupported operand type(s) for +: 'int' and 'str'
```
```python
✅ print(sum([10, 20]))     # 30
```
Files या `split()` से आने वाली values text होती हैं। पूरी list को एक साथ convert करना आप Lesson 06 में loops से सीखेंगे।

---

## Quick recap

| Concept | Example |
|---|---|
| List बनाना | `servers = ["web-1", "db-1"]`, `empty = []` |
| Length | `len(servers)` |
| Item लेना / change करना | `servers[0]`, `servers[0] = "web-2"` |
| Slice | `servers[-3:]` |
| Add | `append()`, `insert()`, `extend()` |
| Remove | `remove()`, `pop()`, `del`, `clear()` |
| Math | `sum()`, `min()`, `max()` |
| Search | `in`, `count()`, `index()` |
| Sort | `sorted(x)` (new list), `x.sort()` (x को change करता है) |
| Real copy | `x.copy()` |
| Tuple | `("ap-south-1", "Mumbai")`, change नहीं हो सकता |
| Unpack | `region, city = location` |

---

## 🏋️ Exercises

हर file `lesson-04-lists-tuples` folder के अंदर बनाएँ और run करें। पहले खुद try करें, फिर solution check करें।

### Exercise 1 — Shopping list 🟢 Easy
`ex1_shopping_list.py` बनाएँ। `shopping = ["milk", "bread", "eggs"]` से start करें।
End में `"butter"` add करें, start में `"coffee"` add करें, और `"bread"` remove करें। Print करें:
```
Items (4): ['coffee', 'milk', 'eggs', 'butter']
Sorted: butter, coffee, eggs, milk
First: coffee | Last: butter
```
✅ Solution: [`solutions/ex1_shopping_list.py`](solutions/ex1_shopping_list.py)

### Exercise 2 — Test scores 🟢 Easy
`ex2_scores.py` बनाएँ जिसमें `scores = [72, 95, 88, 64, 91]` हो। Print करें:
```
Highest: 95 | Lowest: 64
Average: 82.0
Top 2: [95, 91]
```
✅ Solution: [`solutions/ex2_scores.py`](solutions/ex2_scores.py)

### Exercise 3 — Server inventory 🟡 Medium
`ex3_server_inventory.py` बनाएँ जिसमें `servers = ["web-1", "web-2", "db-1"]` हो।
`"cache-1"` add करें, `"web-2"` remove करें, फिर `backup` नाम की **real copy** बनाएँ और `"web-3"` सिर्फ़ backup में add करें। Print करें:
```
Servers (3): cache-1, db-1, web-1
Is db-1 running? True
Is web-2 running? False
Backup list: ['web-1', 'db-1', 'cache-1', 'web-3']
```
✅ Solution: [`solutions/ex3_server_inventory.py`](solutions/ex3_server_inventory.py)

### Exercise 4 — AI chat history 🟡 Medium
`ex4_chat_history.py` बनाएँ। Empty list से start करें और ये 4 messages `append` करें:
```
User: How do I make my app faster?
AI: Add caching and check slow database queries.
User: Which cache should I use?
AI: Redis is a popular choice.
```
फिर **सिर्फ़ last 2 messages** से prompt बनाएँ, हर message अलग line में। Print करें:
```
Total messages: 4
First message: User: How do I make my app faster?
Prompt for the AI:
User: Which cache should I use?
AI: Redis is a popular choice.
```
✅ Solution: [`solutions/ex4_chat_history.py`](solutions/ex4_chat_history.py)

### Exercise 5 — Cloud cost report 🔴 Hard
`ex5_cost_report.py` बनाएँ जिसमें ये हों:
```python
MONTHS = ("Jan", "Feb", "Mar", "Apr", "May", "Jun")
costs = [250.0, 310.5, 290.0, 405.75, 380.0, 460.25]
```
Total, average, सबसे सस्ता और सबसे महंगा month (name के साथ!), top 3 costs, और first month से last month तक की growth percentage में निकालें। Print करें:
```
Total     : $2,096.50
Average   : $349.42
Cheapest  : Jan ($250.00)
Priciest  : Jun ($460.25)
Top 3     : [460.25, 405.75, 380.0]
Growth    : 84.1% from Jan to Jun
```
💡 Hint: `costs.index(max(costs))` सबसे बड़ी cost की position देता है, उससे month का name निकालें।

✅ Solution: [`solutions/ex5_cost_report.py`](solutions/ex5_cost_report.py)

---

➡️ **Next:** Lesson 05 — `if` / `else`: code में decisions लेना
