# Lesson 06 — Loops: काम repeat करना

🌐 [English](README.md) | **हिंदी**

🎯 **Interview prep:** इस lesson के [Interview questions और answers](interview-questions.hi.md)

आपके पास 500 servers की list है। हर server को अलग `if` से check करने के लिए code के 500 blocks लिखने पड़ेंगे। **Loop** से आप काम **एक बार** लिखते हैं और वह हर item के लिए repeat होता है। `if` (Lesson 05) के साथ मिलकर loops ही Python की कुछ lines को real automation में बदलते हैं।

हर topic की अपनी अलग file है। इन्हें order में एक-एक करके run करें:

| # | Topic | File |
|---|---|---|
| 1 | `for` loop | [`01_for_loop.py`](01_for_loop.py) |
| 2 | `range()`: कुछ बार repeat करना | [`02_range.py`](02_range.py) |
| 3 | Loops + `if`: filter, count, total, build | [`03_loop_with_if.py`](03_loop_with_if.py) |
| 4 | `break` और `continue` | [`04_break_continue.py`](04_break_continue.py) |
| 5 | `while` loop | [`05_while_loop.py`](05_while_loop.py) |
| 6 | `enumerate`, `zip`, list comprehensions, nested loops | [`06_loop_tools.py`](06_loop_tools.py) |
| 7 | Real-world example | [`07_real_world_example.py`](07_real_world_example.py) |

```powershell
python lesson-06-loops\01_for_loop.py
```
हर file run करने के बाद नीचे उसका section पढ़ें और output को code से match करें।

---

## 1. `for` loop

▶️ Code: [`01_for_loop.py`](01_for_loop.py) · Run: `python lesson-06-loops\01_for_loop.py`

`for` loop indented lines को list के **हर item के लिए एक बार** repeat करता है:

```python
servers = ["web-1", "web-2", "db-1"]

for server in servers:
    print(f"Checking {server}...")

print("All servers checked.")     # indented नहीं → loop के बाद एक बार run होगा
```

**यह कैसे काम करता है:**

| Round | `server` की value | Print होता है |
|---|---|---|
| 1 | `"web-1"` | `Checking web-1...` |
| 2 | `"web-2"` | `Checking web-2...` |
| 3 | `"db-1"` | `Checking db-1...` |
| — | और items नहीं | loop end हो जाता है |

Rules `if` जैसे ही हैं: line **colon** `:` पर end होती है और body **indented** होती है।

`for` tuples और strings पर भी काम करता है: `for env in ("dev", "prod"):`, `for letter in "AWS":`।

💡 Loop variable का name list के name का **singular** रखें: `for server in servers`, `for cost in costs`, `for message in messages`।

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** list के **हर** server को check, restart, tag या back up करना
- **Cloud:** same app को हर environment में deploy करना: `for env in ("dev", "staging", "prod"):`
- **GenAI:** list के हर question को एक-एक करके AI model को भेजना

---

## 2. `range()`: कुछ बार repeat करना

▶️ Code: [`02_range.py`](02_range.py) · Run: `python lesson-06-loops\02_range.py`

`range()` loop के लिए numbers की sequence देता है:

| Code | Numbers | Notes |
|---|---|---|
| `range(5)` | 0, 1, 2, 3, 4 | 0 से start, **end included नहीं** |
| `range(1, 4)` | 1, 2, 3 | `range(start, stop)` |
| `range(0, 20, 5)` | 0, 5, 10, 15 | `range(start, stop, step)` |
| `range(3, 0, -1)` | 3, 2, 1 | उल्टी counting |

```python
for i in range(1, 4):
    print("Attempt", i)
```

Numbers देखने के लिए इसे list में बदलें: `list(range(1, 11))` → `[1, 2, ..., 10]`।

💡 Slicing की तरह यहाँ भी **end included नहीं** होता। 1 से 10 चाहिए तो `range(1, 11)` लिखें।

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** `web-1` … `web-5` नाम के 5 servers बनाना: `for i in range(1, 6):`
- **Cloud:** fail हुए connection को 3 बार तक retry करना: `for attempt in range(1, 4):`
- **GenAI:** लंबे document को chunks में divide करना: `range(0, len(text), 1000)` हर chunk की start position देता है (Section 7 देखें)

---

## 3. Loops + `if`: filter, count, total, build

▶️ Code: [`03_loop_with_if.py`](03_loop_with_if.py) · Run: `python lesson-06-loops\03_loop_with_if.py`

लगभग हर real loop इन चार में से कोई एक काम करता है:

**Filter**: सिर्फ़ कुछ items पर काम करना:
```python
for cpu in cpu_values:
    if cpu > 90:
        print(f"High CPU: {cpu}%")
```

**Count**: counter को loop से **पहले** `0` से start करें:
```python
high_count = 0
for cpu in cpu_values:
    if cpu > 90:
        high_count += 1          # same है: high_count = high_count + 1
```

**Total**: values add करना:
```python
total = 0
for cost in costs:
    total += cost
```

**New list बनाना**: empty list से start करें और `append` करें:
```python
healthy = []
for cpu in cpu_values:
    if cpu <= 90:
        healthy.append(cpu)
```

**पूरी list convert करना** (Lesson 04 में promise किया था!):
```python
ports = []
for p in "22,80,443".split(","):
    ports.append(int(p))         # [22, 80, 443]
```

💡 `+=` एक shortcut है: `x += 1` का मतलब `x = x + 1`। `-=`, `*=` और `/=` भी होते हैं।

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** सिर्फ़ 90% से ऊपर CPU वाले servers list करना; कितने fail हुए यह count करना; सारे resources की cost add करना
- **Cloud:** file से numbers पढ़ना (ये text में आते हैं) और सबको convert करना
- **GenAI:** कितने AI answers empty थे यह count करना; bill का estimate लगाने के लिए सारी requests के tokens add करना

---

## 4. `break` और `continue`

▶️ Code: [`04_break_continue.py`](04_break_continue.py) · Run: `python lesson-06-loops\04_break_continue.py`

| Keyword | क्या करता है |
|---|---|
| `break` | **पूरा loop** उसी वक्त रोक देता है |
| `continue` | **इस round का बाकी हिस्सा skip** करके अगले item पर चला जाता है |

```python
for server in servers:
    if server == "db-1":
        print("Found the database server!")
        break                    # बाकी check करने की ज़रूरत नहीं

for value in values:
    if not value.isdigit():
        continue                 # bad values skip करो
    total += int(value)
```

**`for` … `else`:** `else` block सिर्फ़ तब run होता है जब loop **बिना** `break` के पूरा हुआ हो। "Not found" messages के लिए useful है:

```python
for server in servers:
    if server == "queue-1":
        break
else:
    print("queue-1 was not found in the list")
```

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** `break`: ज़रूरी server मिलते ही search रोकना; कोई step fail हो तो deployment रोकना
- **Cloud:** `continue`: config file पढ़ते समय empty lines या comment lines skip करना
- **GenAI:** `continue`: AI को भेजने से पहले empty या बहुत छोटे documents skip करना

---

## 5. `while` loop

▶️ Code: [`05_while_loop.py`](05_while_loop.py) · Run: `python lesson-06-loops\05_while_loop.py`

`while` तब **तक** repeat करता है जब तक condition `True` है। इसे तब use करें जब पहले से **पता न हो** कि कितने rounds चाहिए:

```python
count = 3
while count > 0:
    print("Countdown:", count)
    count -= 1        # IMPORTANT: variable change करें, वरना loop कभी end नहीं होगा!
```

**Retry pattern**: cloud code में बहुत common है:

```python
MAX_RETRIES = 3
attempt = 1
while attempt <= MAX_RETRIES:
    # connect करने की कोशिश...
    if result == "success":
        break
    attempt += 1
else:
    print("All retries failed")
```

| | `for` | `while` |
|---|---|---|
| कब use करें | जब list हो या count पता हो | जब कुछ होने **तक** repeat करना हो |
| Example | list का हर server | connect होने तक retry |

⚠️ अगर condition कभी `False` नहीं होती, तो loop **हमेशा** चलता रहता है। Terminal में **Ctrl + C** दबाकर इसे रोकें।

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** कभी-कभी fail होने वाली network call को retry करना; नए server का status "running" होने तक wait करना
- **GenAI:** valid answer मिलने तक AI से पूछते रहना (maximum tries के साथ, ताकि loop हमेशा न चले और आपका bill न बढ़े)

---

## 6. `enumerate`, `zip`, list comprehensions, nested loops

▶️ Code: [`06_loop_tools.py`](06_loop_tools.py) · Run: `python lesson-06-loops\06_loop_tools.py`

**`enumerate`** position **और** item दोनों देता है:
```python
for i, server in enumerate(servers, start=1):
    print(f"{i}. {server}")       # 1. web-1  2. web-2 ...
```

**`zip`** दो lists पर एक साथ loop चलाता है:
```python
for server, cpu in zip(servers, cpu_values):
    print(f"{server}: {cpu}%")
```

**List comprehension** **एक line** में list बनाता है:
```python
upper_names = [s.upper() for s in servers]           # हर item change करना
high = [cpu for cpu in cpu_values if cpu > 50]       # सिर्फ़ कुछ items रखना
ports = [int(p) for p in "22,80,443".split(",")]     # हर item convert करना
```
इसे ऐसे पढ़ें: *"`servers` के हर `s` के लिए `s.upper()` दो"*। यह `append` वाले loop जैसा ही काम करता है, बस छोटा है। इसे **simple** cases के लिए use करें।

**Nested loops**: loop के अंदर loop:
```python
for env in ["dev", "prod"]:
    for app in ["api", "web"]:
        print(f"{env}-{app}")     # dev-api, dev-web, prod-api, prod-web
```

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** server names को उनकी CPU values के साथ `zip` करना; report की lines को number देने के लिए `enumerate`
- **Cloud:** हर combination बनाने के लिए nested loops, जैसे हर region में हर app
- **GenAI:** AI को भेजने से पहले texts की list को एक line में clean करना: `[t.strip() for t in texts if t.strip()]`

---

## 7. Real-world example: सब कुछ एक साथ

▶️ Code: [`07_real_world_example.py`](07_real_world_example.py) · Run: `python lesson-06-loops\07_real_world_example.py`

| Task | Use हुए tools |
|---|---|
| हर server का health check, critical servers इकट्ठा करना | `for`, `zip`, one-line `if`, `append` |
| Log lines पढ़कर errors और warnings count करना | `for`, `split`, `if`/`elif`, counters |
| RAG के लिए document को chunks में divide करना | `range(0, len, step)`, slicing |
| कौन से chunks में कोई word है, यह ढूँढना | list comprehension, `enumerate`, `in` |
| API को 2-2 के batches में requests भेजना | step वाला `range`, slicing |

Output:
```
web-1     45.0%  OK
web-2     93.5%  CRITICAL
db-1      78.0%  OK
cache-1   97.2%  CRITICAL
Critical servers (2): web-2, cache-1

  -> 2026-12-12 10:00:05 ERROR database timeout
  -> 2026-12-12 10:00:12 ERROR disk full
Errors: 2 | Warnings: 1 | Total lines: 5

Chunk 1: 'Python is simple. Cloud platforms run ap'
Chunk 2: 'ps. AI models answer questions using you'
Chunk 3: 'r own documents.'

Chunks that mention 'ai': [2]
Sending batch: ['Q1', 'Q2']
Sending batch: ['Q3', 'Q4']
Sending batch: ['Q5']
```

💡 ध्यान दें कि chunks words को बीच से cut कर रहे हैं (`ap` / `ps`)। Real AI apps आम तौर पर sentences या words पर split करते हैं, और chunks को थोड़ा **overlap** करते हैं ताकि meaning न खोए। Exercise 5 में आप overlap वाला chunker बनाएँगे।

💡 f-string में `{server:<8}` और `{cpu:>5}` text को fixed width तक pad करते हैं (`<` left-aligned, `>` right-aligned), ताकि columns line में दिखें।

---

## ⚠️ Common mistakes

### 1. Colon missing
```python
❌ for s in servers
    print(s)
```
```
SyntaxError: expected ':'
```
```python
✅ for s in servers:
```

### 2. Indentation missing
```python
❌ for s in servers:
print(s)
```
```
IndentationError: expected an indented block after 'for' statement on line 2
```
```python
✅ for s in servers:
    print(s)
```

### 3. List की जगह number पर loop
```python
❌ for i in len(servers):
```
```
TypeError: 'int' object is not iterable
```
```python
✅ for i in range(len(servers)):
✅ for server in servers:            # आम तौर पर यही चाहिए होता है
```

### 4. `range()` में decimal number
```python
❌ for i in range(5.0):
```
```
TypeError: 'float' object cannot be interpreted as an integer
```
```python
✅ for i in range(5):
```

### 5. Off by one 🔴 (कोई error नहीं, एक item missing!)
```python
❌ for i in range(1, 10):     # 1 से 9, 10 missing है!
```
```python
✅ for i in range(1, 11):     # 1 से 10
```

### 6. `print` loop के बाद की जगह अंदर 🔴 (कोई error नहीं, गलत output!)
```python
❌ total = 0
for c in [1, 2, 3]:
    total += c
    print("Total:", total)    # 3 बार print होगा: 1, 3, 6
```
```python
✅ for c in [1, 2, 3]:
    total += c
print("Total:", total)        # एक बार print होगा: 6
```
Indentation decide करता है कि line **हर round** में run होगी या loop के **बाद एक बार**।

### 7. जिस list पर loop चल रहा है उसी से items remove करना 🔴 (कोई error नहीं, items skip!)
```python
❌ nums = [1, 2, 2, 3]
for n in nums:
    if n == 2:
        nums.remove(n)
print(nums)     # [1, 2, 3], एक 2 skip हो गया!
```
```python
✅ nums = [n for n in nums if n != 2]     # [1, 3]
```
Loop के दौरान list change करने पर Python items skip कर देता है। इसकी जगह **new** list बनाएँ।

### 8. `while` loop जो कभी end नहीं होता 🔴 (कोई error नहीं, हमेशा चलता रहेगा!)
```python
❌ count = 3
while count > 0:
    print(count)          # count कभी change नहीं होता → हमेशा चलता रहेगा
```
```python
✅ while count > 0:
    print(count)
    count -= 1
```
ऐसा हो जाए तो program रोकने के लिए **Ctrl + C** दबाएँ।

---

## Quick recap

| Concept | Example |
|---|---|
| List पर loop | `for server in servers:` |
| N बार repeat | `for i in range(5):` |
| Start / step वाला range | `range(1, 11)`, `range(0, 20, 5)` |
| Counter | `count = 0` … `count += 1` |
| Total | `total = 0` … `total += cost` |
| List बनाना | `result = []` … `result.append(x)` |
| Loop रोकना | `break` |
| यह round skip करना | `continue` |
| कुछ होने तक repeat | `while condition:` |
| Position + item | `for i, x in enumerate(items, start=1):` |
| दो lists एक साथ | `for a, b in zip(list1, list2):` |
| One-line list | `[x.upper() for x in items if x]` |

---

## 🏋️ Exercises

हर file `lesson-06-loops` folder के अंदर बनाएँ और run करें। पहले खुद try करें, फिर solution check करें।

### Exercise 1 — Multiplication table 🟢 Easy
`ex1_multiplication_table.py` बनाएँ जिसमें `number = 7` हो। 1 से 10 तक इसकी table print करें:
```
7 x  1 =  7
7 x  2 = 14
...
7 x 10 = 70
```
💡 Hint: `{i:>2}` number को 2 characters तक pad करता है, ताकि columns line में रहें।

✅ Solution: [`solutions/ex1_multiplication_table.py`](solutions/ex1_multiplication_table.py)

### Exercise 2 — Even और odd statistics 🟢 Easy
`ex2_even_odd_stats.py` बनाएँ जिसमें `numbers = [12, 7, 3, 18, 25, 40, 9]` हो। एक ही loop में even numbers collect करें, उन्हें add करें, और odd numbers count करें। Print करें:
```
Even numbers : [12, 18, 40]
Sum of evens : 70
Odd count    : 4
```
✅ Solution: [`solutions/ex2_even_odd_stats.py`](solutions/ex2_even_odd_stats.py)

### Exercise 3 — Cost values clean करके total निकालना 🟡 Medium
`ex3_clean_costs.py` बनाएँ जिसमें यह हो:
```python
costs_text = ["120.5", "80", "N/A", "45.25", "", "300"]
```
Invalid values को `continue` से skip करें, valid values को `float` में convert करें, और उन्हें add करें। Print करें:
```
Skipping invalid value: 'N/A'
Skipping invalid value: ''
Valid costs : [120.5, 80.0, 45.25, 300.0]
Total       : $545.75
Skipped     : 2
```
💡 Hint: dot की वजह से `"45.25".isdigit()` `False` है। `value.replace(".", "", 1).isdigit()` try करें, यह check करने से पहले **एक** dot हटा देता है।

✅ Solution: [`solutions/ex3_clean_costs.py`](solutions/ex3_clean_costs.py)

### Exercise 4 — Server health report 🟡 Medium
`ex4_server_health.py` बनाएँ जिसमें ये हों:
```python
servers = ["web-1", "web-2", "db-1", "cache-1", "queue-1"]
cpu_values = [55, 91, 82, 30, 96]
```
90 से ऊपर → `CRITICAL`, 75 से ऊपर → `WARNING`, बाकी `OK`। हर line को number दें, critical servers count करें, और **पहला** critical server याद रखें। Print करें:
```
1. web-1     55%  OK
2. web-2     91%  CRITICAL
3. db-1      82%  WARNING
4. cache-1   30%  OK
5. queue-1   96%  CRITICAL
Critical servers: 2
First critical  : web-2
```
💡 Hint: दोनों tools combine कर सकते हैं: `for i, (server, cpu) in enumerate(zip(servers, cpu_values), start=1):`। `first_critical = None` से start करें और उसे सिर्फ़ तब set करें जब वह अभी भी `None` हो।

✅ Solution: [`solutions/ex4_server_health.py`](solutions/ex4_server_health.py)

### Exercise 5 — Overlap वाला document chunker (RAG) 🔴 Hard
`ex5_rag_chunker.py` बनाएँ जिसमें ये हों:
```python
document = ("Kubernetes runs containers. Containers package apps. "
            "Python apps often call AI models. AI models need clean data.")
CHUNK_SIZE = 30
OVERLAP = 10
```
Document को 30 characters के chunks में divide करें, जहाँ हर chunk पिछले chunk के **last 10 characters repeat** करे (यानी अगला chunk 20 characters बाद start हो)। कोई chunk end तक पहुँच जाए तो रुक जाएँ। फिर ढूँढें कि किन chunks में word `"models"` है। Print करें:
```
Document length: 113 characters
Chunks created : 6
1: 'Kubernetes runs containers. Co'
2: 'ainers. Containers package app'
3: 'ackage apps. Python apps often'
4: 'apps often call AI models. AI '
5: 'odels. AI models need clean da'
6: 'd clean data.'
Chunks containing 'models': [4, 5]
```
💡 Hint: `range(0, len(document), CHUNK_SIZE - OVERLAP)` हर chunk की start position देता है। जब `start + CHUNK_SIZE >= len(document)` हो तो `break` use करें।

✅ Solution: [`solutions/ex5_rag_chunker.py`](solutions/ex5_rag_chunker.py)

---

➡️ **Next:** Lesson 07 — Dictionaries और Sets: labels के साथ data store करना
