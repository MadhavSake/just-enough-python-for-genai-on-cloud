# Lesson 02 — Interview Questions और Answers

🌐 [English](interview-questions.md) | **हिंदी** · ⬅️ [Lesson पर वापस](README.hi.md)

Levels: 🟢 Basic · 🟡 Intermediate · 🔴 Tricky

---

### 1. Python में variable क्या है? 🟢

<details>
<summary>👀 Answer देखें</summary>

Variable एक **name है जो memory में stored value को refer करता है**। इसे `=` से बनाते हैं:
```python
region = "ap-south-1"
```
पहले type declare नहीं करना पड़ता। Value assign करते ही Python variable बना देता है।

</details>

---

### 2. Python के basic data types कौन से हैं? 🟢

<details>
<summary>👀 Answer देखें</summary>

| Type | Example |
|---|---|
| `int` | `10` |
| `float` | `3.14` |
| `str` | `"hello"` |
| `bool` | `True`, `False` |

(आगे आप `list`, `tuple`, `dict`, `set` और `None` भी use करेंगे।)

</details>

---

### 3. "Python is dynamically typed" का क्या मतलब है? 🟡

<details>
<summary>👀 Answer देखें</summary>

Type **value** का होता है, variable का नहीं। Same variable अलग-अलग time पर अलग types hold कर सकता है, और Python program run होते समय types check करता है:
```python
x = 5        # int
x = "five"   # अब str - यह allowed है
```
Java जैसी statically typed languages में type declare करना पड़ता है और वह change नहीं हो सकता।

</details>

---

### 4. Variable का type कैसे check करते हैं? 🟢

<details>
<summary>👀 Answer देखें</summary>

`type()` use करें:
```python
type(3.5)    # <class 'float'>
```
कोई value किसी specific type की है या नहीं, यह check करने के लिए `isinstance()`:
```python
isinstance(3.5, float)   # True
```

</details>

---

### 5. `/` और `//` में क्या difference है? 🟢

<details>
<summary>👀 Answer देखें</summary>

- `/` normal division है और **हमेशा float return करता है**: `7 / 2` → `3.5`, `6 / 2` → `3.0`
- `//` floor division है और **decimal part हटा देता है** (नीचे की तरफ round करता है): `7 // 2` → `3`

</details>

---

### 6. `%` operator क्या करता है? Real use बताइए। 🟢

<details>
<summary>👀 Answer देखें</summary>

`%` (modulo) **remainder** return करता है: `7 % 2` → `1`।
Real uses:
- Even/odd check: `n % 2 == 0`
- हर Nth time कुछ करना: `if attempt % 10 == 0: print("still retrying...")`

</details>

---

### 7. Type conversion क्या है? इसकी ज़रूरत क्यों पड़ती है? 🟢

<details>
<summary>👀 Answer देखें</summary>

`int()`, `float()`, `str()`, `bool()` से value को एक type से दूसरे type में बदलना।
ज़रूरत इसलिए पड़ती है क्योंकि user input, files, environment variables और API responses ज़्यादातर **text** देते हैं। Math से पहले convert करना पड़ता है:
```python
replicas = int("3")
```

</details>

---

### 8. Implicit और explicit type conversion में क्या difference है? 🟡

<details>
<summary>👀 Answer देखें</summary>

- **Implicit:** जब safe हो तो Python खुद convert करता है: `3 + 2.5` → `5.5` (int, float बन जाता है)
- **Explicit:** आप खुद convert करते हैं: `int("3")`, `str(100)`

Python कभी भी text को अपने आप number में convert नहीं करता, इसीलिए `"3" + 1` fail होता है।

</details>

---

### 9. `"5" + 1` run करने पर क्या होगा? 🟢

<details>
<summary>👀 Answer देखें</summary>

**`TypeError`** आएगा: `str` और `int` को add नहीं कर सकते।
आपको क्या चाहिए, उसके हिसाब से fix करें:
```python
int("5") + 1     # 6     (math)
"5" + str(1)     # "51"  (text जोड़ना)
```

</details>

---

### 10. `int(9.99)` क्या return करता है? क्या यह `round(9.99)` जैसा है? 🟡

<details>
<summary>👀 Answer देखें</summary>

- `int(9.99)` → `9`, यह decimal part को **cut** कर देता है
- `round(9.99)` → `10`, यह nearest number पर **round** करता है

</details>

---

### 11. `int("3.5")` पर क्या होगा? 🔴

<details>
<summary>👀 Answer देखें</summary>

**`ValueError`**, क्योंकि `int()` decimal point वाले text को convert नहीं कर सकता।
दो steps में convert करें:
```python
int(float("3.5"))   # 3
```

</details>

---

### 12. f-string क्या है? इसे prefer क्यों करते हैं? 🟢

<details>
<summary>👀 Answer देखें</summary>

Quotes से पहले `f` वाली string, जिसमें `{ }` के अंदर variables या expressions होते हैं:
```python
f"Cost: {cost:.2f}"
```
Prefer इसलिए करते हैं क्योंकि यह `+` से जोड़ने के मुकाबले **ज़्यादा readable** है, values को अपने आप text में convert करती है, और `:.2f`, `:,` और `%` जैसी formatting support करती है।

</details>

---

### 13. `0.1 + 0.2` exactly `0.3` क्यों नहीं होता? 🔴

<details>
<summary>👀 Answer देखें</summary>

```python
0.1 + 0.2   # 0.30000000000000004
```
Floats binary में store होते हैं, और कुछ decimals (जैसे 0.1) exactly store नहीं हो पाते, इसलिए छोटी सी गड़बड़ी दिखती है।
- Display के लिए format करें: `f"{0.1 + 0.2:.2f}"` → `0.30`
- पैसों जैसे cases में, जहाँ exact value ज़रूरी है, `decimal` module use करें।

</details>

---

### 14. `True + True` क्या return करता है? 🔴

<details>
<summary>👀 Answer देखें</summary>

`2`। Python में `bool`, `int` का subtype है: `True` का मतलब `1` और `False` का मतलब `0` है।
इसीलिए `sum([True, False, True])` → `2`। यह गिनने का आसान तरीका है कि कितने checks pass हुए।

</details>

---

### 15. Python में "falsy" values कौन सी हैं? 🟡

<details>
<summary>👀 Answer देखें</summary>

वो values जो `bool()` से `False` बन जाती हैं:
`0`, `0.0`, `""` (empty string), `None`, `False`, और empty collections जैसे `[]` और `{}`।
बाकी लगभग सब "truthy" हैं: `bool("no")` → `True` (non-empty text truthy होता है!)।

</details>

---

### 16. क्या Python case-sensitive है? 🟢

<details>
<summary>👀 Answer देखें</summary>

हाँ। `price`, `Price` और `PRICE` तीन अलग variables हैं।

</details>

---

### 17. Variable names के rules क्या हैं? 🟢

<details>
<summary>👀 Answer देखें</summary>

- Letters, numbers और `_` हो सकते हैं
- Number से start नहीं हो सकता (`2price` ❌)
- Space या `-` जैसे symbols नहीं हो सकते (`total-price` ❌)
- Python keyword नहीं हो सकता (`class`, `if`, `for`, `True` ❌)
- Convention (PEP 8): variables के लिए `snake_case`

</details>

---

### 18. क्या Python में constants होते हैं? 🟡

<details>
<summary>👀 Answer देखें</summary>

Truly नहीं। Python में value को lock करने वाला कोई keyword नहीं है। **Convention** के हिसाब से `UPPER_CASE` names (जैसे `MAX_RETRIES = 3`) को constants माना जाता है, और developers इन्हें change नहीं करते।

</details>

---

### 19. एक line में multiple variables कैसे assign करते हैं? दो variables swap कैसे करते हैं? 🟡

<details>
<summary>👀 Answer देखें</summary>

```python
region, replicas = "ap-south-1", 3     # multiple assignment

a, b = 1, 2
a, b = b, a                            # swap: अब a = 2, b = 1
```
Temporary variable की ज़रूरत नहीं।

</details>

---

## 🌍 Real-world scenario questions

### 20. एक setting `MAX_RETRIES` की value `"5"` आती है। आपका code `MAX_RETRIES * 2` करता है और `55` print होता है। क्यों? 🟡

<details>
<summary>👀 Answer देखें</summary>

`"5" * 2` text को repeat करता है → `"55"`। Value `str` है, `int` नहीं।
Fix: math से पहले `max_retries = int(MAX_RETRIES)` करें।

</details>

### 21. आप AI model को `temperature="0.7"` भेजते हैं और error आता है। गलती क्या है? 🟡

<details>
<summary>👀 Answer देखें</summary>

AI service को **float** चाहिए, लेकिन आपने **string** भेजी। `temperature=0.7` (बिना quotes) use करें, या `float("0.7")` से convert करें।

</details>

### 22. Variable में stored log message को prompt में कैसे डालेंगे? 🟢

<details>
<summary>👀 Answer देखें</summary>

f-string से:
```python
prompt = f"Explain this error in simple words: {error_message}"
```

</details>

### 23. Monthly cloud cost को `$1,234.50` जैसे कैसे दिखाएँगे? 🟢

<details>
<summary>👀 Answer देखें</summary>

```python
cost = 1234.5
print(f"Monthly cost: ${cost:,.2f}")   # Monthly cost: $1,234.50
```

</details>
