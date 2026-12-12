# Lesson 02 — Variables, Data Types और f-strings

🌐 [English](README.md) | **हिंदी**

🎯 **Interview prep:** इस lesson के [Interview questions और answers](interview-questions.hi.md)

हर topic की अपनी अलग file है। इन्हें order में एक-एक करके run करें:

| # | Topic | File |
|---|---|---|
| 1 | Variables | [`01_variables.py`](01_variables.py) |
| 2 | Data types | [`02_data_types.py`](02_data_types.py) |
| 3 | Math | [`03_math.py`](03_math.py) |
| 4 | Type conversion | [`04_type_conversion.py`](04_type_conversion.py) |
| 5 | f-strings | [`05_f_strings.py`](05_f_strings.py) |
| 6 | Naming rules | [`06_naming_rules.py`](06_naming_rules.py) |
| 7 | Real-world example | [`07_real_world_example.py`](07_real_world_example.py) |

```powershell
python lesson-02-variables-datatypes\01_variables.py
```
हर file run करने के बाद नीचे उसका section पढ़ें और output को code से match करें।

---

## 1. Variable क्या है?

▶️ Code: [`01_variables.py`](01_variables.py) · Run: `python lesson-02-variables-datatypes\01_variables.py`

Variable एक **box** जैसा है जिस पर name का label लगा हो। आप box में value store करते हैं, और बाद में उसी name से value वापस use करते हैं।

```python
product = "Notebook"
```

इसे right से left पढ़ें: *`"Notebook"` value को `product` नाम के box में store करो।*
यहाँ `=` का मतलब **"equal" नहीं** है, इसका मतलब है **"store करो"**।

Variable की value change भी हो सकती है। New value पुरानी value को replace कर देती है:

```python
quantity = 3
quantity = 4      # अब box में 4 है, पुराना 3 हट गया
```

### 🌍 Real projects में इसका use कहाँ होता है?
Variables से settings एक ही जगह रहती हैं, ताकि same value बार-बार type न करनी पड़े।

- **Cloud:** region, bucket name, server name
  ```python
  region = "ap-south-1"
  bucket_name = "my-app-logs"
  ```
- **GenAI:** कौन सा AI model use करना है, और user का question
  ```python
  model_name = "my-ai-model"
  user_question = "Summarize this log file"
  ```

---

## 2. Data types: value किस type की है?

▶️ Code: [`02_data_types.py`](02_data_types.py) · Run: `python lesson-02-variables-datatypes\02_data_types.py`

Python हर value का **type** याद रखता है। ये 4 types सबसे ज़्यादा use होते हैं:

| Type | Meaning | Example |
|---|---|---|
| `str` (string) | Text, **हमेशा quotes के अंदर** | `"Notebook"` |
| `int` (integer) | Whole number, बिना decimal point | `3` |
| `float` | Decimal point वाला number | `49.5` |
| `bool` (boolean) | सिर्फ़ दो values: `True` या `False` | `True` |

`type()` बताता है कि value किस type की है:

```python
print(price, type(price))    # 49.5 <class 'float'>
```

⚠️ `"3"` और `3` same नहीं हैं। पहला text है, दूसरा number।
⚠️ `True` और `False` का first letter capital होना चाहिए। `true` लिखने पर error आएगा।

### 🌍 Real projects में इसका use कहाँ होता है?
| Type | Cloud example | GenAI example |
|---|---|---|
| `str` | server ID, file path, region | AI को भेजा गया prompt, AI का answer |
| `int` | servers की count, retry count | `max_tokens` (AI के answer की max length) |
| `float` | cost per hour, CPU usage `0.75` | `temperature = 0.7` (AI कितना creative होगा) |
| `bool` | `encryption_enabled = True` | `stream = False` (answer word by word दिखाना है या एक साथ) |

💡 Cloud और AI services को **correct type** चाहिए। जहाँ `0.7` (float) चाहिए वहाँ `"0.7"` (text) भेजेंगे तो error आएगा।

---

## 3. Math

▶️ Code: [`03_math.py`](03_math.py) · Run: `python lesson-02-variables-datatypes\03_math.py`

```python
total = quantity * price     # 4 × 49.5 = 198.0
```

| Symbol | Operation | Example | Result |
|---|---|---|---|
| `+` | Add | `7 + 2` | 9 |
| `-` | Subtract | `7 - 2` | 5 |
| `*` | Multiply | `7 * 2` | 14 |
| `/` | Divide (result हमेशा float) | `7 / 2` | 3.5 |
| `//` | Divide, decimal part हटाकर | `7 // 2` | 3 |
| `%` | Remainder, यानी divide के बाद जो बचता है | `7 % 2` | 1 |
| `**` | Power | `2 ** 3` | 8 (2 × 2 × 2) |

💡 `%` का common use: अगर `number % 2` का result `0` है, तो number even है।

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:**
  - Server की monthly cost: `cost_per_hour * 24 * 30`
  - Disk usage %: `used_gb / total_gb * 100`
  - Batches: 1000 files को 100-100 के groups में → `1000 // 100` = 10 batches
- **GenAI:**
  - AI की cost: `(tokens_used / 1000) * price_per_1k_tokens`
  - बड़े document को छोटे pieces (chunks) में divide करना: `total_characters // chunk_size`

---

## 4. Type conversion: एक type को दूसरे type में बदलना

▶️ Code: [`04_type_conversion.py`](04_type_conversion.py) · Run: `python lesson-02-variables-datatypes\04_type_conversion.py`

जब user कुछ type करता है, या program कोई file read करता है, तो numbers भी **text (`str`)** के रूप में आते हैं। Math करने से पहले उन्हें number में convert करना पड़ता है:

```python
age_text = "20"             # यह text है
age_number = int(age_text)  # अब यह number है
print(age_number + 1)       # 21 ✅
```

Convert नहीं करेंगे तो:

```python
print(age_text + 1)   # ❌ TypeError: text और number को add नहीं कर सकते
```

| Function | क्या करता है | Example → Result |
|---|---|---|
| `int()` | Whole number बनाता है | `int("20")` → `20` · `int(9.99)` → `9` (decimal part cut हो जाता है, round नहीं होता) |
| `float()` | Decimal number बनाता है | `float("3.75")` → `3.75` |
| `str()` | Text बनाता है | `str(100)` → `"100"` |

### 🌍 Real projects में इसका use कहाँ होता है?
Real code में यह सबसे ज़्यादा use होने वाले topics में से एक है। **Settings, config files, command-line input और web services से values अक्सर text में आती हैं।**

- **Cloud:** apps अपनी settings *environment variables* से लेती हैं (ये आप आगे सीखेंगे)। ये हमेशा text होते हैं:
  ```python
  replicas_text = "3"            # setting से आया, इसलिए text है
  replicas = int(replicas_text)  # math से पहले convert करें
  ```
- **GenAI:** AI हमेशा text में answer देता है। उससे *"1 से 10 में rating दो"* पूछेंगे तो `"8"` आएगा, `8` नहीं। Compare या add करने से पहले `int()` use करें।

---

## 5. f-strings: text के अंदर value डालना

▶️ Code: [`05_f_strings.py`](05_f_strings.py) · Run: `python lesson-02-variables-datatypes\05_f_strings.py`

Quotes से पहले `f` लगाएँ और variables को `{ }` के अंदर लिखें:

```python
print(f"You bought {quantity} x {product}")
# You bought 4 x Notebook
```

`{ }` के अंदर math भी कर सकते हैं:

```python
print(f"Math inside braces: {quantity * price}")   # 198.0
```

**Formatting**: value के बाद `:` और format code लिखें:

| आप लिखते हैं | Meaning | Output |
|---|---|---|
| `{total:.2f}` | Decimal point के बाद exactly 2 digits | `198.00` |
| `{1234567.891:,.2f}` | Comma separators + 2 decimal digits | `1,234,567.89` |
| `{0.856:.1%}` | Percentage में, 1 decimal digit तक | `85.6%` |

💡 सबसे ज़्यादा `:.2f` use होता है, खासकर price दिखाने के लिए।

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:**
  - Resource names: `f"{env}-{app}-bucket"` → `prod-payments-bucket`
  - Log messages: `f"Deployed {app} version {version}"`
  - Cost reports: `f"Monthly cost: ${cost:,.2f}"` → `Monthly cost: $1,234.50`
  - Cloud storage में file path: `f"s3://{bucket}/logs/{date}/app.log"`
- **GenAI:** **prompts बनाना**, AI apps में f-strings का सबसे common use:
  ```python
  prompt = f"You are a cloud expert. Explain this error in simple words: {error_message}"
  ```

---

## 6. Variable names के rules

▶️ Code: [`06_naming_rules.py`](06_naming_rules.py) · Run: `python lesson-02-variables-datatypes\06_naming_rules.py`

- ✅ Lowercase words, बीच में underscore: `total_price`, `first_name`
- ❌ Name number से start नहीं हो सकता: `2price = 5` → error
- ❌ Name में space नहीं हो सकता: `total price = 5` → error
- ⚠️ Python small और capital letters में difference करता है: `price` और `Price` दो अलग variables हैं
- 💡 ऐसा name रखें जिससे value का meaning clear हो: `p` से better है `price_per_item`
- 🔒 जो values कभी change नहीं होनी चाहिए, उन्हें CAPITAL letters में लिखते हैं। इन्हें **constants** कहते हैं:

```python
TAX_RATE = 0.18
print(f"Tax: {total * TAX_RATE:.2f}")    # Tax: 35.64
```

### 🌍 Real projects में इसका use कहाँ होता है?
- **Constants** में वो settings रखते हैं जो program चलते समय change नहीं होतीं:
  `MAX_RETRIES = 3`, `DEFAULT_REGION = "ap-south-1"`, `MODEL_NAME = "my-ai-model"`, `MAX_TOKENS = 500`
- Team में **अच्छे names** बहुत important हैं: `server_count` सबको समझ आता है, `sc` किसी को नहीं। Real companies में code review में यह check होता है।

---

## 7. Real-world example: सब कुछ एक साथ

▶️ Code: [`07_real_world_example.py`](07_real_world_example.py) · Run: `python lesson-02-variables-datatypes\07_real_world_example.py`

एक छोटा script जो cloud errors के बारे में AI model के लिए request तैयार करता है। इसमें **इस lesson का हर topic** use हुआ है:

| Topic | Code की line |
|---|---|
| Constants | `MAX_TOKENS = 500` |
| Variables + types | `region = "ap-south-1"`, `auto_restart = True` |
| Type conversion | `error_count = int(error_count_text)` |
| Math | `max_cost = (MAX_TOKENS / 1000) * PRICE_PER_1K_TOKENS` |
| f-strings | `prompt = f"The service {service} in {region} had {error_count} errors..."` |

Output:
```
Bucket name : prod-payments-api-logs
Auto restart: True
Prompt      : The service payments-api in ap-south-1 had 12 errors in the last hour. Suggest next steps.
Model       : my-ai-model, max cost per request: $0.0075
```
अभी हम real AI call नहीं कर रहे, वह आगे के lesson में आएगा। लेकिन request तैयार करने वाला code बिल्कुल ऐसा ही दिखता है।

---

## ⚠️ Common mistakes

### 1. Text और number को `+` से जोड़ना
```python
❌ print("Total: " + 62.5)
```
```
TypeError: can only concatenate str (not "float") to str
```
```python
✅ print(f"Total: {62.5}")
```
`+` text और numbers को नहीं जोड़ सकता। f-string use करें (या `str(62.5)`)।

### 2. Text में stored number पर math करना
```python
❌ age = "20"
print(age + 1)
```
```
TypeError: can only concatenate str (not "int") to str
```
```python
✅ age = int("20")
print(age + 1)
```
पहले `int()` या `float()` से text को number में convert करें।

### 3. Decimal point वाले text पर `int()`
```python
❌ int("3.5")
```
```
ValueError: invalid literal for int() with base 10: '3.5'
```
```python
✅ int(float("3.5"))
```
पहले `float` में convert करें, फिर `int` में।

### 4. Lowercase `true` / `false`
```python
❌ in_stock = true
```
```
NameError: name 'true' is not defined. Did you mean: 'True'?
```
```python
✅ in_stock = True
```
`True` और `False` हमेशा capital letter से start होते हैं।

### 5. Number से start होने वाला variable name
```python
❌ 2price = 5
```
```
SyntaxError: invalid decimal literal
```
```python
✅ price2 = 5
```
Name में numbers हो सकते हैं, लेकिन शुरुआत में नहीं।

### 6. Variable name में space
```python
❌ total price = 5
```
```
SyntaxError: invalid syntax
```
```python
✅ total_price = 5
```
Space की जगह `_` use करें।

### 7. Variable बनाने से पहले use करना
```python
❌ print(f"Total: {total}")
total = 100
```
```
NameError: name 'total' is not defined
```
```python
✅ total = 100
print(f"Total: {total}")
```
Python top से bottom run होता है। पहले variable बनाएँ, फिर use करें।

### 8. Silent bug: error नहीं, लेकिन answer गलत 🔴
```python
replicas = "5"
print(replicas * 2)     # 55 print होगा, 10 नहीं!
```
`"5" * 2` text को repeat करता है, इसलिए **कोई error नहीं आता**, बस result गलत होता है। ऐसे bugs ढूँढना सबसे मुश्किल होता है। Text में आने वाली values को हमेशा convert करें: `int(replicas) * 2` → `10`।

---

## Quick recap

| Concept | Example |
|---|---|
| Variable बनाना | `quantity = 3` |
| Type check करना | `type(quantity)` |
| Math | `total = quantity * price` |
| Text को number में convert करना | `int("20")`, `float("3.75")` |
| f-string | `f"Total: {total:.2f}"` |
| Constant | `TAX_RATE = 0.18` |

---

## 🏋️ Exercises

हर file `lesson-02-variables-datatypes` folder के अंदर बनाएँ और run करें। पहले खुद try करें, फिर solution check करें।

### Exercise 1 — Shopping bill 🟢 Easy
`ex1_bill.py` बनाएँ जिसमें `item_name` (text, जैसे `"Pen"`), `quantity` (whole number, जैसे `5`) और `price_per_item` (decimal number, जैसे `12.5`) हों। Total को code में calculate करें और print करें:
```
You bought 5 Pen. Total price: 62.50
```
✅ Solution: [`solutions/ex1_bill.py`](solutions/ex1_bill.py)

### Exercise 2 — Temperature converter 🟢 Easy
`ex2_temperature.py` बनाएँ। `celsius = 36.6` store करें, formula `F = C × 9 / 5 + 32` से convert करें, और 2 decimals के साथ print करें:
```
36.6°C = 97.88°F
```
✅ Solution: [`solutions/ex2_temperature.py`](solutions/ex2_temperature.py)

### Exercise 3 — Cloud server cost 🟡 Medium
`ex3_server_cost.py` बनाएँ। एक server की cost `0.0416` dollars per hour है, आप `3` servers चलाते हैं, और एक month में `730` hours होते हैं (इसे **constant** बनाएँ)। Monthly और yearly cost को commas और 2 decimals के साथ print करें:
```
Monthly cost for 3 servers: $91.10
Yearly cost: $1,093.25
```
✅ Solution: [`solutions/ex3_server_cost.py`](solutions/ex3_server_cost.py)

### Exercise 4 — Job runtime converter 🟡 Medium
`ex4_time_converter.py` बनाएँ। एक job `135` minutes चला। `//` और `%` use करके इसे hours और minutes में print करें:
```
The job took 2 hours and 15 minutes
```
✅ Solution: [`solutions/ex4_time_converter.py`](solutions/ex4_time_converter.py)

### Exercise 5 — AI request cost estimator 🔴 Hard
`ex5_ai_cost.py` बनाएँ। ये values **text में** आती हैं: `input_tokens_text = "1200"`, `output_tokens_text = "350"`, `requests_per_day_text = "1000"`। Prices (constants): input `0.003` और output `0.015` dollars per 1000 tokens; एक month में `30` days।
एक request की cost, monthly cost, और हर request की cost में output tokens का share कितना है, यह calculate करें। Print करें:
```
Cost per request : $0.00885
Monthly cost     : $265.50
Output share     : 59.3%
```
✅ Solution: [`solutions/ex5_ai_cost.py`](solutions/ex5_ai_cost.py)
