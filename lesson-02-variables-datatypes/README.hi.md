# Lesson 02 — Variables, Data Types और f-strings

🌐 [English](README.md) | **हिंदी**

हर topic की अपनी अलग file है। इन्हें order में एक-एक करके run करें:

| # | Topic | File |
|---|---|---|
| 1 | Variables | [`01_variables.py`](01_variables.py) |
| 2 | Data types | [`02_data_types.py`](02_data_types.py) |
| 3 | Math | [`03_math.py`](03_math.py) |
| 4 | Type conversion | [`04_type_conversion.py`](04_type_conversion.py) |
| 5 | f-strings | [`05_f_strings.py`](05_f_strings.py) |
| 6 | Naming rules | [`06_naming_rules.py`](06_naming_rules.py) |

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

## Exercise 1: Shopping bill

इसी folder में `bill.py` नाम की new file बनाएँ, जिसमें ये variables हों:
- `item_name` (text), जैसे `"Pen"`
- `quantity` (whole number), जैसे `5`
- `price_per_item` (decimal number), जैसे `12.5`

f-string use करके यह print करें:

```
You bought 5 Pen. Total price: 62.50
```

**Bonus:** total को code में calculate करें। `62.50` खुद type न करें।

Run करने के लिए:

```powershell
python lesson-02-variables-datatypes\bill.py
```

_पहले खुद try करें, solution बाद में add किया जाएगा।_
