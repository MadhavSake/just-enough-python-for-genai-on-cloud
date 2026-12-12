# Lesson 03 — Strings: Text के साथ काम करना

🌐 [English](README.md) | **हिंदी**

🎯 **Interview prep:** इस lesson के [Interview questions और answers](interview-questions.hi.md)

Cloud और AI के काम में आप जो भी handle करते हैं, वह लगभग सब text होता है: file names, server IDs, log lines, और AI model का हर prompt और answer। इस lesson में आप सीखेंगे कि text को कैसे cut, clean, search और combine करते हैं।

हर topic की अपनी अलग file है। इन्हें order में एक-एक करके run करें:

| # | Topic | File |
|---|---|---|
| 1 | Creating strings | [`01_creating_strings.py`](01_creating_strings.py) |
| 2 | Indexing & slicing | [`02_indexing_slicing.py`](02_indexing_slicing.py) |
| 3 | Changing text (methods) | [`03_changing_text.py`](03_changing_text.py) |
| 4 | Searching text | [`04_searching_text.py`](04_searching_text.py) |
| 5 | split & join | [`05_split_join.py`](05_split_join.py) |
| 6 | Real-world example | [`06_real_world_example.py`](06_real_world_example.py) |

```powershell
python lesson-03-strings\01_creating_strings.py
```
हर file run करने के बाद नीचे उसका section पढ़ें और output को code से match करें।

---

## 1. Strings बनाना

▶️ Code: [`01_creating_strings.py`](01_creating_strings.py) · Run: `python lesson-03-strings\01_creating_strings.py`

**String** quotes के अंदर लिखा text है। Single `'...'` और double `"..."` quotes दोनों same काम करते हैं:

```python
city = "Paris"
country = 'France'
```

Text के अंदर एक type का quote हो, तो बाहर दूसरे type का quote use करें:

```python
message = "It's working"
```

**Triple quotes** से कई lines वाला text बनता है:

```python
note = """Line one
Line two
Line three"""
```

**Escape characters** backslash `\` से start होते हैं और उनका special meaning होता है:

| लिखें | Meaning | Example | Output |
|---|---|---|---|
| `\n` | New line | `"First\nSecond"` | First *(new line)* Second |
| `\t` | Tab (बड़ा space) | `"Name:\tAlex"` | `Name:	Alex` |
| `\"` | Double quote | `"He said \"Hi\""` | `He said "Hi"` |
| `\\` | एक backslash | `"C:\\Users"` | `C:\Users` |

**Raw strings:** quotes से पहले `r` लगाएँ, तो backslashes जैसे हैं वैसे ही रहते हैं। Windows paths के लिए बहुत useful:

```python
print(r"C:\new\test")    # C:\new\test
```

`len()` characters count करता है। Spaces भी count होते हैं:

```python
len("Hello World")    # 11
```

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** file paths, server names, region names, error messages, ये सब strings हैं
- **GenAI:** लंबा prompt आम तौर पर **triple quotes** में लिखा जाता है, ताकि पढ़ना easy हो:
  ```python
  prompt = """You are a helpful cloud expert.
  Answer in 3 short bullet points.
  Question: Why is my server slow?"""
  ```
- **GenAI:** AI model को text भेजने से पहले `len()` से पता चलता है कि text कितना लंबा है (AI models की size limit होती है)

---

## 2. Indexing और slicing

▶️ Code: [`02_indexing_slicing.py`](02_indexing_slicing.py) · Run: `python lesson-03-strings\02_indexing_slicing.py`

String के हर character का एक position number होता है, जिसे **index** कहते हैं। Counting **0** से start होती है, 1 से नहीं:

```
 P   Y   T   H   O   N
 0   1   2   3   4   5     ← index
-6  -5  -4  -3  -2  -1     ← negative index (end से count करता है)
```

**Indexing** से **एक** character मिलता है:

```python
word = "PYTHON"
word[0]     # 'P'  (first)
word[-1]    # 'N'  (last)
```

**Slicing** से text का **एक part** मिलता है: `text[start:end]`। `start` included होता है, `end` **नहीं**:

| Code | Result | Meaning |
|---|---|---|
| `word[0:2]` | `PY` | positions 0 और 1 |
| `word[2:5]` | `THO` | positions 2, 3, 4 |
| `word[:3]` | `PYT` | शुरुआत से position 2 तक |
| `word[3:]` | `HON` | position 3 से end तक |
| `word[-3:]` | `HON` | last 3 characters |
| `word[::2]` | `PTO` | हर 2nd character |
| `word[::-1]` | `NOHTYP` | reversed |

💡 याद रखने का easy तरीका: `text[:3]` = **first 3** characters, `text[-3:]` = **last 3** characters।

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** log की date से year, month और day निकालना:
  ```python
  date = "2026-12-12"
  date[:4]     # '2026'
  ```
- **Cloud (security):** account number के सिर्फ़ last 4 digits दिखाना: `account[-4:]`
- **GenAI:** लंबे AI answer का short preview दिखाना: `answer[:100] + "..."`
- **GenAI:** बड़े document को pieces (chunks) में cut करके AI model को भेजना: `text[0:1000]`, `text[1000:2000]`...

---

## 3. Text बदलना (string methods)

▶️ Code: [`03_changing_text.py`](03_changing_text.py) · Run: `python lesson-03-strings\03_changing_text.py`

**Method** एक function है जो किसी value से जुड़ा होता है। इसे dot और brackets से call करते हैं: `text.upper()`।

| Method | क्या करता है | Example → Result |
|---|---|---|
| `upper()` | सब CAPITAL letters | `"alex".upper()` → `ALEX` |
| `lower()` | सब small letters | `"ALEX".lower()` → `alex` |
| `title()` | हर Word का First Letter Capital | `"alex johnson".title()` → `Alex Johnson` |
| `capitalize()` | सिर्फ़ पहला letter capital | `"alex johnson".capitalize()` → `Alex johnson` |
| `strip()` | दोनों ends से spaces हटाता है | `"  hi  ".strip()` → `hi` |
| `lstrip()` / `rstrip()` | सिर्फ़ left / right से spaces हटाता है | `"  hi  ".lstrip()` → `hi  ` |
| `replace(old, new)` | हर match को replace करता है | `"a b c".replace(" ", "-")` → `a-b-c` |

**Strings immutable हैं**, यानी change नहीं हो सकतीं। Method एक **new** string देता है, original वैसी ही रहती है:

```python
env = "PROD"
env.lower()
print(env)          # PROD  (change नहीं हुआ!)

env = env.lower()   # result store करें
print(env)          # prod
```

**Chaining:** एक के बाद एक कई methods use कर सकते हैं। ये left से right run होते हैं:

```python
"  My App  ".strip().lower().replace(" ", "-")    # 'my-app'
```

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** resource names अक्सर lowercase और बिना spaces के होने चाहिए। User के text को valid name में बदलें:
  ```python
  "  Payments API  ".strip().lower().replace(" ", "-")    # 'payments-api'
  ```
- **Cloud:** settings `"PROD"`, `"Prod"` या `"prod"` किसी भी form में आ सकती हैं। `.lower()` use करें ताकि सब match हों।
- **GenAI:** AI answers की शुरुआत या end में अक्सर extra spaces या new lines होती हैं। Use करने से पहले हमेशा `.strip()` से clean करें।
- **GenAI:** prompt template भरना: `template.replace("{QUESTION}", user_question)`

---

## 4. Text में search करना

▶️ Code: [`04_searching_text.py`](04_searching_text.py) · Run: `python lesson-03-strings\04_searching_text.py`

| Tool | क्या देता है | Example → Result |
|---|---|---|
| `in` | `True` / `False`: अंदर है या नहीं? | `"timeout" in log` → `True` |
| `startswith()` | `True` / `False` | `log.startswith("ERROR")` → `True` |
| `endswith()` | `True` / `False` | `"report.pdf".endswith(".pdf")` → `True` |
| `find()` | पहले match की position, न मिले तो `-1` | `log.find("database")` → `7` |
| `count()` | कितनी बार आया | `"banana".count("a")` → `3` |
| `isdigit()` | सिर्फ़ digits? | `"12345".isdigit()` → `True` · `"12.5".isdigit()` → `False` |
| `isalpha()` | सिर्फ़ letters? | `"Alex".isalpha()` → `True` |
| `isspace()` | सिर्फ़ spaces? | `"   ".isspace()` → `True` |

⚠️ Search **case-sensitive** होता है: `"error" in "ERROR: ..."` का result `False` है। पहले lowercase में convert करें:

```python
"error" in log.lower()    # True
```

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** logs में problem वाली lines ढूँढना: `"ERROR" in line`, `"timeout" in line.lower()`
- **Cloud:** upload से पहले file type check करना: `file_name.endswith(".csv")`
- **Cloud:** convert करने से पहले check करना कि value number है: `"8080".isdigit()`
- **GenAI:** check करना कि AI के answer में ज़रूरी word है या नहीं: `"yes" in answer.lower()`
- **GenAI (safety):** AI को भेजने से पहले check करना कि user के message में कोई not-allowed word तो नहीं

---

## 5. split और join

▶️ Code: [`05_split_join.py`](05_split_join.py) · Run: `python lesson-03-strings\05_split_join.py`

**`split()`** text को pieces में तोड़ता है और strings की एक **list** देता है (lists Lesson 04 में cover होंगी। अभी के लिए indexing की तरह `[0]`, `[1]`... से piece निकालें):

```python
words = "Python is easy to learn".split()    # spaces पर split
# ['Python', 'is', 'easy', 'to', 'learn']
words[0]      # 'Python'
len(words)    # 5
```

किसी भी separator पर split कर सकते हैं:

```python
parts = "alex,25,paris".split(",")    # ['alex', '25', 'paris']
parts[2]                              # 'paris'
```

**maxsplit:** सिर्फ़ पहली N बार split करना:

```python
"2026-12-12 ERROR Disk is almost full".split(" ", 2)
# ['2026-12-12', 'ERROR', 'Disk is almost full']
```

**`join()`** इसका उल्टा है, यह pieces को जोड़ता है। **Separator पहले** लिखें:

```python
"-".join(["prod", "payments", "bucket"])    # 'prod-payments-bucket'
```

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** cloud ID (AWS **ARN**) के parts निकालना:
  ```python
  arn = "arn:aws:ec2:ap-south-1:123456789012:instance/i-0abc123def"
  arn.split(":")[3]    # 'ap-south-1'  (region)
  ```
- **Cloud:** CSV file की line पढ़ना: `line.split(",")`
- **Cloud:** parts से names बनाना: `"-".join([env, app, "logs"])`
- **GenAI:** AI answer के words count करना: `len(answer.split())`
- **GenAI:** कई छोटे text pieces को एक prompt में जोड़ना: `"\n".join(pieces)`

---

## 6. Real-world example: सब कुछ एक साथ

▶️ Code: [`06_real_world_example.py`](06_real_world_example.py) · Run: `python lesson-03-strings\06_real_world_example.py`

यह script सिर्फ़ इस lesson के tools से 5 real tasks करता है:

| Task | Use हुए tools |
|---|---|
| AWS ARN से service, region और instance ID निकालना | `split(":")`, indexing |
| Log line से date, level और message निकालना | `split(" ", 4)`, `in`, `lower()` |
| Messy user text से valid bucket name बनाना | `strip()`, `lower()`, `replace()`, f-string |
| AI answer clean करके check करना | `strip()`, `in`, `split()`, `len()` |
| लंबे text का short preview दिखाना | slicing `[:40]` |

इस file में एक new trick है: `split()` से **एक साथ कई variables** भर सकते हैं। Variables की count pieces की count के equal होनी चाहिए:

```python
log_date, log_time, level, app, message = log_line.split(" ", 4)
```

Output:
```
Service: ec2 | Region: ap-south-1 | Instance: i-0abc123def
[ERROR] payments-api at 10:15:32: Timeout connecting to database
Needs attention: True
Bucket name: prod-payments-api-logs
AI answer: The error is caused by a database TIMEOUT. Restart the connection pool.
Mentions timeout: True
Word count: 12
Preview: Python is a popular language for buildin...
```

---

## ⚠️ Common mistakes

### 1. Index out of range
```python
❌ word = "PYTHON"
print(word[10])
```
```
IndexError: string index out of range
```
```python
✅ print(word[-1])     # last character, किसी भी length के लिए काम करता है
```
`"PYTHON"` में 6 characters हैं, इसलिए last index `5` है, `6` नहीं।

### 2. एक character बदलने की कोशिश
```python
❌ word = "PYTHON"
word[0] = "J"
```
```
TypeError: 'str' object does not support item assignment
```
```python
✅ word = "J" + word[1:]     # JYTHON
```
Strings immutable हैं। इसकी जगह new string बनाएँ।

### 3. Result store करना भूल जाना 🔴 (कोई error नहीं!)
```python
❌ env = "PROD"
env.lower()
print(env)      # PROD
```
```python
✅ env = env.lower()
print(env)      # prod
```
Methods **new** string return करते हैं। Store नहीं करेंगे तो change खो जाएगा।

### 4. Brackets `()` भूल जाना
```python
❌ print(name.upper)
```
```
<built-in method upper of str object at 0x7f1eb1397360>
```
```python
✅ print(name.upper())
```
`()` के बिना method run नहीं होता, Python बस उसे describe कर देता है।

### 5. Case-sensitive search 🔴 (कोई error नहीं!)
```python
❌ "error" in "ERROR: disk full"      # False
```
```python
✅ "error" in "ERROR: disk full".lower()      # True
```

### 6. Windows paths में backslashes 🔴 (कोई error नहीं!)
```python
❌ print("C:\new\test")
```
```
C:
ew	est
```
```python
✅ print(r"C:\new\test")      # C:\new\test
```
`\n` new line बन गया और `\t` tab बन गया। Raw string (`r"..."`) या `\\` use करें।

### 7. split() के result में text जोड़ना
```python
❌ parts = "a,b".split(",")
print(parts + "c")
```
```
TypeError: can only concatenate list (not "str") to list
```
```python
✅ print(parts[0] + "c")      # ac
```
`split()` एक **list** देता है, string नहीं। पहले एक piece निकालें।

---

## Quick recap

| Concept | Example |
|---|---|
| String बनाना | `"Paris"`, `'Paris'`, `"""many lines"""` |
| New line / tab | `"\n"`, `"\t"` |
| Raw string | `r"C:\new"` |
| Length | `len(text)` |
| एक character | `text[0]`, `text[-1]` |
| Text का part | `text[2:5]`, `text[:3]`, `text[-3:]` |
| Reverse | `text[::-1]` |
| Case बदलना | `upper()`, `lower()`, `title()` |
| Spaces clean करना | `strip()` |
| Replace | `replace(" ", "-")` |
| Search | `in`, `find()`, `startswith()`, `endswith()`, `count()` |
| Split / join | `text.split(",")`, `"-".join(pieces)` |

---

## 🏋️ Exercises

हर file `lesson-03-strings` folder के अंदर बनाएँ और run करें। पहले खुद try करें, फिर solution check करें।

### Exercise 1 — Name formatter 🟢 Easy
`ex1_name_formatter.py` बनाएँ जिसमें `full_name = "   alex   johnson  "` हो (extra spaces पर ध्यान दें)।
इसे clean करें, title case में बदलें, और initials निकालें। Print करें:
```
Name: Alex Johnson | Initials: AJ | Length: 12
```
💡 Hint: बिना arguments वाला `split()` बीच के extra spaces भी हटा देता है।

✅ Solution: [`solutions/ex1_name_formatter.py`](solutions/ex1_name_formatter.py)

### Exercise 2 — Email parts 🟢 Easy
`ex2_email_parts.py` बनाएँ जिसमें `email = "Alex.Johnson@Example.com"` हो। इसे lowercase करें, फिर `@` पर split करें। Print करें:
```
Username: alex.johnson
Domain: example.com
Is .com: True
```
✅ Solution: [`solutions/ex2_email_parts.py`](solutions/ex2_email_parts.py)

### Exercise 3 — Cloud resource name 🟡 Medium
`ex3_resource_name.py` बनाएँ जिसमें `app_name = "  Payments API  "` और `env = "PROD"` हों।
`env-app-bucket` format में bucket name बनाएँ (सब lowercase, spaces की जगह `-`)। Print करें:
```
Bucket name: prod-payments-api-bucket
Length: 24
Is production: True
```
✅ Solution: [`solutions/ex3_resource_name.py`](solutions/ex3_resource_name.py)

### Exercise 4 — Log line parser 🟡 Medium
`ex4_log_parser.py` बनाएँ जिसमें यह हो:
```python
log_line = "2026-12-12 14:02:11 WARNING auth-service Too many login attempts"
```
इसे date, time, level, service और message में split करें (message में भी spaces हैं!)। Print करें:
```
Date    : 2026-12-12
Time    : 14:02:11
Level   : WARNING
Service : auth-service
Message : Too many login attempts
Year    : 2026
```
✅ Solution: [`solutions/ex4_log_parser.py`](solutions/ex4_log_parser.py)

### Exercise 5 — Hidden account ID के साथ Cloud ARN parser 🔴 Hard
`ex5_arn_parser.py` बनाएँ जिसमें यह हो:
```python
arn = "arn:aws:ec2:ap-south-1:123456789012:instance/i-0abc123def"
```
Service, region, account ID और resource निकालें। Account ID को last 4 digits छोड़कर **hide** करें (`*` repetition और slicing use करें)। Print करें:
```
Service  : EC2
Region   : ap-south-1
Account  : ********9012
Resource : instance -> i-0abc123def
```
✅ Solution: [`solutions/ex5_arn_parser.py`](solutions/ex5_arn_parser.py)
