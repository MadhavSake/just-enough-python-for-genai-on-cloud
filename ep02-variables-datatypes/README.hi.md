# Episode 02 — Variables, Data Types और f-strings

🌐 [English](README.md) | **हिंदी**

Lesson का code: [`variables.py`](variables.py)

```powershell
python ep02-variables-datatypes\variables.py
```
पहले इसे चलाइए, फिर नीचे का हर हिस्सा पढ़िए और output की हर line को उस code से मिलाइए जिसने उसे print किया।

---

## 1. Variable क्या है?

Variable एक **डिब्बे** जैसा है जिस पर नाम का label लगा हो। आप उसमें कोई value रखते हैं, और बाद में उसी नाम से वह value वापस निकालते हैं।

```python
product = "Notebook"
```

इसे दाएँ से बाएँ पढ़िए: *`"Notebook"` नाम की value को `product` नाम के डिब्बे में रख दो।*
यहाँ `=` का मतलब **"बराबर है" नहीं**, बल्कि **"रख दो"** है।

Variable की value बदली भी जा सकती है। नई value पुरानी value की जगह ले लेती है:

```python
quantity = 3
quantity = 4      # अब डिब्बे में 4 है, पुराना 3 हट गया
```

---

## 2. Data types: value किस प्रकार की है?

Python हर value का **type** (प्रकार) याद रखता है। सबसे ज़्यादा काम आने वाले 4 types:

| Type | मतलब | Example |
|---|---|---|
| `str` (string) | शब्द या text, **हमेशा quotes के अंदर** | `"Notebook"` |
| `int` (integer) | पूर्णांक, यानी बिना दशमलव की संख्या | `3` |
| `float` | दशमलव वाली संख्या | `49.5` |
| `bool` (boolean) | सिर्फ़ दो values: `True` या `False` | `True` |

`type()` बताता है कि कोई value किस type की है:

```python
print(price, type(price))    # 49.5 <class 'float'>
```

⚠️ `"3"` और `3` अलग हैं। पहला text है और दूसरा संख्या।
⚠️ `True` और `False` का पहला अक्षर capital होना चाहिए। `true` लिखने पर error आएगा।

---

## 3. गणित (Math)

```python
total = quantity * price     # 4 × 49.5 = 198.0
```

| Symbol | काम | Example | Result |
|---|---|---|---|
| `+` | जोड़ | `7 + 2` | 9 |
| `-` | घटाव | `7 - 2` | 5 |
| `*` | गुणा | `7 * 2` | 14 |
| `/` | भाग (जवाब हमेशा float) | `7 / 2` | 3.5 |
| `//` | भाग, दशमलव वाला हिस्सा हटाकर | `7 // 2` | 3 |
| `%` | शेषफल (remainder), यानी भाग के बाद जो बचे | `7 % 2` | 1 |
| `**` | घात (power) | `2 ** 3` | 8 (2 × 2 × 2) |

💡 `%` का एक आम उपयोग: अगर `संख्या % 2` का जवाब `0` है, तो संख्या सम (even) है।

---

## 4. Type conversion: एक type को दूसरे type में बदलना

जब user कुछ type करता है, या program कोई file पढ़ता है, तो संख्याएँ भी **text (`str`) के रूप में** आती हैं। गणित करने से पहले उन्हें संख्या में बदलना पड़ता है:

```python
age_text = "20"             # यह text है
age_number = int(age_text)  # अब यह संख्या है
print(age_number + 1)       # 21 ✅
```

अगर conversion नहीं करेंगे:

```python
print(age_text + 1)   # ❌ TypeError: text और संख्या को जोड़ा नहीं जा सकता
```

| Function | क्या करता है | Example → Result |
|---|---|---|
| `int()` | पूर्णांक बनाता है | `int("20")` → `20` · `int(9.99)` → `9` (दशमलव कट जाता है, round नहीं होता) |
| `float()` | दशमलव संख्या बनाता है | `float("3.75")` → `3.75` |
| `str()` | text बनाता है | `str(100)` → `"100"` |

---

## 5. f-strings: text के अंदर value डालना

Quotes से पहले `f` लगाइए और variables को `{ }` के अंदर लिखिए:

```python
print(f"You bought {quantity} x {product}")
# You bought 4 x Notebook
```

`{ }` के अंदर गणित भी किया जा सकता है:

```python
print(f"Math inside braces: {quantity * price}")   # 198.0
```

**Formatting**: value के बाद `:` और format code लिखिए:

| आप लिखते हैं | मतलब | Output |
|---|---|---|
| `{total:.2f}` | दशमलव के बाद ठीक 2 अंक | `198.00` |
| `{1234567.891:,.2f}` | हज़ार पर comma + दशमलव के बाद 2 अंक | `1,234,567.89` |
| `{0.856:.1%}` | प्रतिशत (percentage) में, 1 दशमलव अंक तक | `85.6%` |

💡 सबसे ज़्यादा `:.2f` काम आता है, खासकर कीमत (price) दिखाने के लिए।

---

## 6. Variable के नाम रखने के नियम

- ✅ छोटे अक्षरों के शब्द, बीच में underscore: `total_price`, `first_name`
- ❌ नाम संख्या से शुरू नहीं हो सकता: `2price = 5` → error
- ❌ नाम में space नहीं हो सकता: `total price = 5` → error
- ⚠️ Python छोटे और बड़े अक्षरों में फ़र्क करता है: `price` और `Price` दो अलग variables हैं
- 💡 ऐसा नाम रखिए जिससे value का मतलब समझ आए: `p` से बेहतर `price_per_item` है
- 🔒 जो values कभी नहीं बदलनी चाहिए, उन्हें CAPITAL अक्षरों में लिखते हैं। इन्हें **constants** कहते हैं:

```python
TAX_RATE = 0.18
print(f"Tax: {total * TAX_RATE:.2f}")    # Tax: 35.64
```

---

## संक्षेप में (Quick recap)

| Concept | Example |
|---|---|
| Variable बनाना | `quantity = 3` |
| Type देखना | `type(quantity)` |
| गणित | `total = quantity * price` |
| Text को संख्या में बदलना | `int("20")`, `float("3.75")` |
| f-string | `f"Total: {total:.2f}"` |
| Constant | `TAX_RATE = 0.18` |

---

## Exercise 1: Shopping bill

इसी folder में `bill.py` नाम की नई file बनाइए, जिसमें ये variables हों:
- `item_name` (text), जैसे `"Pen"`
- `quantity` (पूर्णांक), जैसे `5`
- `price_per_item` (दशमलव संख्या), जैसे `12.5`

f-string का उपयोग करके यह print कीजिए:

```
You bought 5 Pen. Total price: 62.50
```

**Bonus:** total को code में calculate कीजिए। `62.50` खुद मत लिखिए।

चलाने के लिए:

```powershell
python ep02-variables-datatypes\bill.py
```

_Episode publish होने के बाद solution जोड़ा जाएगा।_
