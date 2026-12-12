# Lesson 05 — if / else: Decisions लेना

🌐 [English](README.md) | **हिंदी**

🎯 **Interview prep:** इस lesson के [Interview questions और answers](interview-questions.hi.md)

अब तक आपके code की हर line top से bottom तक run होती थी। Real programs को **decide** करना पड़ता है: *अगर* CPU बहुत high है तो alert भेजो; *अगर* environment production है तो बड़े servers use करो; *अगर* AI का answer empty है तो फिर से पूछो। इस lesson में आप सीखेंगे कि code decisions कैसे लेता है।

हर topic की अपनी अलग file है। इन्हें order में एक-एक करके run करें:

| # | Topic | File |
|---|---|---|
| 1 | Comparison operators | [`01_comparisons.py`](01_comparisons.py) |
| 2 | `if` और `else` | [`02_if_else.py`](02_if_else.py) |
| 3 | ज़्यादा choices के लिए `elif` | [`03_elif.py`](03_elif.py) |
| 4 | `and`, `or`, `not` | [`04_and_or_not.py`](04_and_or_not.py) |
| 5 | Values को safely check करना | [`05_checking_values.py`](05_checking_values.py) |
| 6 | Nested `if` और one-line `if` | [`06_nested_and_short_if.py`](06_nested_and_short_if.py) |
| 7 | Real-world example | [`07_real_world_example.py`](07_real_world_example.py) |

```powershell
python lesson-05-if-else\01_comparisons.py
```
हर file run करने के बाद नीचे उसका section पढ़ें और output को code से match करें।

---

## 1. Comparison operators

▶️ Code: [`01_comparisons.py`](01_comparisons.py) · Run: `python lesson-05-if-else\01_comparisons.py`

Comparison एक yes/no question पूछता है। Answer हमेशा **`True` या `False`** होता है (Lesson 02 वाला `bool`):

| Operator | Meaning | Example (`cpu = 85`) | Result |
|---|---|---|---|
| `>` | greater than | `cpu > 80` | `True` |
| `<` | less than | `cpu < 80` | `False` |
| `>=` | greater than or equal | `cpu >= 85` | `True` |
| `<=` | less than or equal | `cpu <= 50` | `False` |
| `==` | equal to | `cpu == 85` | `True` |
| `!=` | not equal to | `cpu != 85` | `False` |

⚠️ `=` value **store** करता है। `==` दो values को **compare** करता है। इन्हें mix करना beginners की सबसे common mistake है।

Strings भी compare हो सकती हैं, और यह **case-sensitive** है: `"prod" == "PROD"` का result `False` है।

Answer को variable में store कर सकते हैं, और एक ही बार में range check कर सकते हैं:

```python
is_high = cpu > 80      # True
50 <= cpu <= 90         # True: cpu 50 और 90 के बीच है?
```

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** `cpu > 80`, `disk_free_gb < 10`, `status_code == 200` (200 का मतलब web request successful), `env != "prod"`
- **GenAI:** `len(prompt) > max_length`, `tokens_used >= token_limit`, `confidence >= 7`

---

## 2. `if` और `else`

▶️ Code: [`02_if_else.py`](02_if_else.py) · Run: `python lesson-05-if-else\02_if_else.py`

`if` indented lines को **सिर्फ़ तब run करता है जब condition `True` हो**:

```python
if cpu > 90:
    print("CPU is very high!")
    print("Consider adding a server.")

print("This line always runs (it is not indented).")
```

`if` / `else`: दोनों में से **exactly एक** block हमेशा run होता है:

```python
if disk_used_percent > 80:
    print("Disk almost full")
else:
    print("Disk is fine")
```

**3 rules:**
1. `if` वाली line **colon** `:` पर end होती है
2. अंदर की lines **indented** होती हैं। Standard 4 spaces है (VS Code में Tab दबाने पर ये add हो जाते हैं)
3. `else` के साथ कोई condition नहीं होती, और यह भी `:` पर end होता है

💡 **Indentation** (line की शुरुआत के spaces) से Python को पता चलता है कि कौन सी lines `if` के अंदर हैं। दूसरी languages `{ }` use करती हैं, Python spaces use करता है। इसीलिए Lesson 01 में extra spaces के बारे में warning दी थी।

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** `if disk > 80:` alert भेजो, `else:` कुछ मत करो
- **Cloud:** `if status_code == 200:` request successful, `else:` error log करो
- **GenAI:** `if answer:` user को दिखाओ, `else:` "Please try again" दिखाओ

---

## 3. ज़्यादा choices के लिए `elif`

▶️ Code: [`03_elif.py`](03_elif.py) · Run: `python lesson-05-if-else\03_elif.py`

`elif` का मतलब है "else if"। जब **दो से ज़्यादा** paths हों तब इसे use करें:

```python
if cpu > 90:
    status = "CRITICAL"
elif cpu > 75:
    status = "WARNING"
elif cpu > 50:
    status = "NORMAL"
else:
    status = "LOW"
```

Python **top से bottom** check करता है और **सिर्फ़ पहला `True` वाला block** run करता है। उसके बाद का सब skip हो जाता है।

⚠️ **Order matter करता है।** `cpu = 78` के साथ अगर `cpu > 50` पहले check होता, तो वही match हो जाता और result `NORMAL` आता, जो गलत है। हमेशा **सबसे strict** condition पहले check करें।

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** alert levels (`CRITICAL` / `WARNING` / `OK`), environment के हिसाब से server size (`prod` → large, `staging` → medium, बाकी small)
- **Cloud:** web status codes: `200` → OK, `404` → not found, `500` → server error
- **GenAI:** user की request के हिसाब से काम चुनना: question → AI को भेजो, file upload → file process करो, बाकी → help दिखाओ

---

## 4. `and`, `or`, `not`

▶️ Code: [`04_and_or_not.py`](04_and_or_not.py) · Run: `python lesson-05-if-else\04_and_or_not.py`

| Operator | `True` कब होता है | Example |
|---|---|---|
| `and` | जब **दोनों** sides `True` हों | `cpu > 80 and memory > 80` |
| `or` | जब **कम से कम एक** side `True` हो | `cpu > 80 or memory > 80` |
| `not` | जब value `False` हो (यह उसे उल्टा कर देता है) | `not maintenance_mode` |

| | Result |
|---|---|
| `True and True` | `True` |
| `True and False` | `False` |
| `True or False` | `True` |
| `False or False` | `False` |
| `not True` | `False` |

इन्हें combine करें, और meaning clear रखने के लिए **brackets use करें**:

```python
if env == "prod" and (cpu > 80 or memory > 80):
    print("Alert the on-call team!")
```

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** सिर्फ़ production में alert: `env == "prod" and cpu > 90`
- **Cloud:** अगर **कोई भी** check fail हो तो server unhealthy है: `cpu > 90 or memory > 90 or disk > 90`
- **GenAI:** answer में **कोई भी** sensitive word हो तो block करो: `"password" in text or "secret" in text`

---

## 5. Values को safely check करना

▶️ Code: [`05_checking_values.py`](05_checking_values.py) · Run: `python lesson-05-if-else\05_checking_values.py`

अब आप पहले **check करके** पिछले lessons की कई mistakes fix कर सकते हैं:

**`in` / `not in`**: value allowed है या नहीं?

```python
VALID_ENVS = ("dev", "staging", "prod")
if env in VALID_ENVS:
    ...
```

**Remove करने से पहले check करना** (Lesson 04 की mistake):

```python
if "web-9" in servers:
    servers.remove("web-9")
```

**Convert करने से पहले check करना** (Lesson 02 की mistake):

```python
if replicas_text.isdigit():
    replicas = int(replicas_text)
```

**Truthy और falsy**: empty values `False` की तरह count होती हैं, इसलिए इन्हें सीधे check कर सकते हैं:

| Falsy (`False` की तरह count) | Truthy (`True` की तरह count) |
|---|---|
| `""` (empty text), `0`, `0.0`, `[]`, `()`, `None`, `False` | लगभग बाकी सब: `"hi"`, `5`, `["a"]` |

```python
if ai_answer:          # यह same है: if ai_answer != ""
    print("Got an answer")

if not queue:          # list empty हो तो True
    print("No jobs waiting")
```

**`None`** का मतलब है "अभी कोई value नहीं"। इसे `is None` से check करें:

```python
if api_key is None:
    print("API key is missing")
```

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** कुछ भी create करने से पहले unknown environments या regions reject करना: `if region not in ALLOWED_REGIONS:`
- **Cloud:** कोई ज़रूरी setting missing हो तो पहले ही रुक जाना: `if db_password is None:`
- **GenAI:** AI call **empty** answer भी return कर सकती है, इसलिए use करने से पहले हमेशा `if not answer:` check करें

---

## 6. Nested `if` और one-line `if`

▶️ Code: [`06_nested_and_short_if.py`](06_nested_and_short_if.py) · Run: `python lesson-05-if-else\06_nested_and_short_if.py`

**Nested `if`** एक `if` के अंदर दूसरा `if` है। इसे एक level और indent करें:

```python
if env == "prod":
    print("Checking production...")
    if cpu > 90:
        print("  Production CPU is critical")
    else:
        print("  Production CPU is fine")
```

💡 बहुत सारे levels पढ़ने में मुश्किल होते हैं। अक्सर `and` ज़्यादा clean होता है: `if env == "prod" and cpu > 90:`

**One-line `if`** (इसे *conditional expression* कहते हैं) दो values में से एक चुनता है:

```python
status = "FULL" if disk > 80 else "OK"
```

इसे ऐसे पढ़ें: *disk > 80 है तो status "FULL", वरना "OK"*। इसे सिर्फ़ **simple** choices के लिए use करें।

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** `replicas = 3 if env == "prod" else 1`
- **Cloud:** nested checks: पहले "क्या यह production है?", फिर "कौन सा alert level?"
- **GenAI:** `model = "large-model" if long_question else "small-fast-model"` (easy questions के लिए छोटा model सस्ता और fast होता है)

---

## 7. Real-world example: सब कुछ एक साथ

▶️ Code: [`07_real_world_example.py`](07_real_world_example.py) · Run: `python lesson-05-if-else\07_real_world_example.py`

| Task | Use हुए tools |
|---|---|
| 3 levels वाला server health check | `if` / `elif` / `else`, `or` |
| Validation के साथ हर environment की settings | `not in`, `strip()`, `lower()` |
| 80% और 100% पर budget alert | comparisons, `elif`, `:.0%` |
| AI answer दिखाने से पहले check करना (empty? sensitive? बहुत लंबा?) | `not`, `in`, `or`, `len()`, slicing |
| Short questions के लिए सस्ता AI model चुनना | one-line `if` |

Output:
```
[CRITICAL] web-1: CPU 88.5%, Memory 91.0%, Disk 45.0%
prod: 3 replicas, log level WARNING
Budget warning: 91% used
Answer: Restart the service and check the database connection.
Using large-model for: Summarize this 40-page architecture document
```

---

## ⚠️ Common mistakes

### 1. `==` की जगह `=`
```python
❌ if cpu = 95:
```
```
SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?
```
```python
✅ if cpu == 95:
```

### 2. Colon missing
```python
❌ if cpu > 90
    print("High")
```
```
SyntaxError: expected ':'
```
```python
✅ if cpu > 90:
```

### 3. Indentation missing
```python
❌ if cpu > 90:
print("High")
```
```
IndentationError: expected an indented block after 'if' statement on line 2
```
```python
✅ if cpu > 90:
    print("High")
```

### 4. Uneven indentation
```python
❌ if cpu > 90:
    print("a")
  print("b")
```
```
IndentationError: unindent does not match any outer indentation level
```
✅ हर level के लिए exactly 4 spaces use करें। VS Code में **Tab** दबाएँ, वह आपके लिए 4 spaces add कर देता है।

### 5. `elif` की जगह `else if`
```python
❌ else if cpu > 50:
```
```
SyntaxError: expected ':'
```
```python
✅ elif cpu > 50:
```

### 6. Text को number से compare करना
```python
❌ replicas = "5"
if replicas > 3:
```
```
TypeError: '>' not supported between instances of 'str' and 'int'
```
```python
✅ if int(replicas) > 3:
```

### 7. `or` का trap 🔴 (कोई error नहीं, हमेशा True!)
```python
❌ env = "qa"
if env == "dev" or "prod":
    print("matched!")     # "qa" के लिए भी "matched!" print होगा
```
```python
✅ if env == "dev" or env == "prod":
✅ if env in ("dev", "prod"):        # और भी better
```
Python इसे `(env == "dev") or ("prod")` की तरह पढ़ता है। `"prod"` जैसी non-empty string truthy होती है, इसलिए पूरी condition हमेशा `True` होती है।

### 8. `elif` का गलत order 🔴 (कोई error नहीं, गलत answer!)
```python
❌ if cpu > 50:
    status = "NORMAL"
elif cpu > 90:
    status = "CRITICAL"     # कभी नहीं पहुँचेगा: 95 पहले ही "> 50" से match हो गया
```
```python
✅ if cpu > 90:
    status = "CRITICAL"
elif cpu > 50:
    status = "NORMAL"
```

---

## Quick recap

| Concept | Example |
|---|---|
| Compare | `>`, `<`, `>=`, `<=`, `==`, `!=` |
| Range check | `50 <= cpu <= 90` |
| if / else | `if cpu > 90:` … `else:` … |
| ज़्यादा choices | `elif cpu > 75:` |
| Combine | `and`, `or`, `not` |
| Allowed value? | `if env in VALID_ENVS:` |
| Empty? | `if not answer:` |
| कोई value नहीं? | `if api_key is None:` |
| One-line if | `"FULL" if disk > 80 else "OK"` |

---

## 🏋️ Exercises

हर file `lesson-05-if-else` folder के अंदर बनाएँ और run करें। पहले खुद try करें, फिर solution check करें।

### Exercise 1 — Even or odd 🟢 Easy
`ex1_even_odd.py` बनाएँ जिसमें `number = 7` हो। Print करें कि यह even है या odd:
```
7 is odd
```
💡 Hint: Lesson 02 का `%` use करें।

✅ Solution: [`solutions/ex1_even_odd.py`](solutions/ex1_even_odd.py)

### Exercise 2 — Grade calculator 🟢 Easy
`ex2_grade.py` बनाएँ जिसमें `score = 82` हो। Grades: 90+ → A, 80+ → B, 70+ → C, 60+ → D, बाकी F। 60 या उससे ज़्यादा score PASS है (one-line `if` use करें)। Print करें:
```
Score: 82 | Grade: B | Result: PASS
```
✅ Solution: [`solutions/ex2_grade.py`](solutions/ex2_grade.py)

### Exercise 3 — Server resource alert 🟡 Medium
`ex3_resource_alert.py` बनाएँ जिसमें `server = "db-1"`, `cpu = 87.5`, `disk = 92.0` हों।
CPU और disk दोनों के लिए: 90 से ऊपर → `CRITICAL`, 75 से ऊपर → `WARNING`, बाकी `OK`। फिर action decide करें: कोई भी CRITICAL → on-call engineer को page करो; कोई भी WARNING → ticket बनाओ; बाकी none। Print करें:
```
db-1 CPU  : 87.5% -> WARNING
db-1 Disk : 92.0% -> CRITICAL
Action: page the on-call engineer
```
✅ Solution: [`solutions/ex3_resource_alert.py`](solutions/ex3_resource_alert.py)

### Exercise 4 — Environment config 🟡 Medium
`ex4_env_config.py` बनाएँ जिसमें `VALID_ENVS = ("dev", "staging", "prod")` और `env_input = "  Staging "` हों।
Input clean करें। Valid नहीं है तो error print करें। वरना set करें: prod → 3 replicas, large; staging → 2, medium; dev → 1, small। Debug mode सिर्फ़ dev के लिए `on` है। Print करें:
```
Environment : staging
Replicas    : 2
Server size : medium
Debug mode  : off
```
फिर `env_input` को `"qa"` करें और check करें कि यह आता है:
```
Error: 'qa' is not valid. Use: dev, staging, prod
```
✅ Solution: [`solutions/ex4_env_config.py`](solutions/ex4_env_config.py)

### Exercise 5 — AI response checker 🔴 Hard
`ex5_ai_response_check.py` बनाएँ जिसमें ये हों:
```python
MAX_LENGTH = 60
ai_answer = "\n  The deployment failed because the container ran out of memory.  "
confidence_text = "8"
```
1. Answer clean करें। Empty है → `EMPTY`। उसमें "password" या "api key" है (किसी भी case में) → `BLOCKED`। `MAX_LENGTH` से लंबा है → सिर्फ़ first 60 characters + `...` दिखाएँ। बाकी में पूरा दिखाएँ।
2. `confidence_text` text में आता है। Whole number है तो: 7+ → HIGH, 4+ → MEDIUM, बाकी LOW। नहीं है तो print करें कि यह invalid है।

Print करें:
```
Status: OK (shortened)
Answer: The deployment failed because the container ran out of memor...
Confidence: 8/10 (HIGH)
```
✅ Solution: [`solutions/ex5_ai_response_check.py`](solutions/ex5_ai_response_check.py)

---

➡️ **Next:** Lesson 06 — Loops: list के हर item के लिए काम repeat करना
