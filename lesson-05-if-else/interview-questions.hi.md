# Lesson 05 — Interview Questions और Answers

🌐 [English](interview-questions.md) | **हिंदी** · ⬅️ [Lesson पर वापस](README.hi.md)

Levels: 🟢 Basic · 🟡 Intermediate · 🔴 Tricky

---

### 1. `=` और `==` में क्या difference है? 🟢

<details>
<summary>👀 Answer देखें</summary>

- `=` **assignment** है: यह variable में value store करता है (`x = 5`)
- `==` **comparison** है: यह check करता है कि दो values equal हैं या नहीं, और `True` या `False` return करता है (`x == 5`)

</details>

---

### 2. Python में comparison operators कौन से हैं? 🟢

<details>
<summary>👀 Answer देखें</summary>

`==` (equal), `!=` (not equal), `>`, `<`, `>=`, `<=`। ये सब `bool` return करते हैं।

</details>

---

### 3. `if` / `elif` / `else` कैसे काम करता है? 🟢

<details>
<summary>👀 Answer देखें</summary>

Python conditions को **top से bottom** check करता है और **पहली** `True` condition का block run करता है। बाकी skip हो जाते हैं। कोई भी `True` न हो, तो `else` block run होता है (अगर है तो)।

</details>

---

### 4. Python में indentation important क्यों है? 🟢

<details>
<summary>👀 Answer देखें</summary>

Python indentation (line की शुरुआत के spaces) से decide करता है कि कौन सी lines `if`, `else` या loop जैसे block में belong करती हैं। दूसरी languages `{ }` use करती हैं। गलत indentation से `IndentationError` आता है, या उससे भी बुरा, code गलत जगह run हो जाता है। Standard हर level के लिए 4 spaces है (PEP 8)।

</details>

---

### 5. क्या `if` के बाद `else` ज़रूरी है? क्या `else` के बिना `elif` हो सकता है? 🟢

<details>
<summary>👀 Answer देखें</summary>

नहीं, `else` optional है। आप अकेला `if`, या `if` + `elif` (कितने भी) रख सकते हैं, आख़िरी `else` के साथ या उसके बिना।

</details>

---

### 6. `and`, `or` और `not` क्या करते हैं? 🟢

<details>
<summary>👀 Answer देखें</summary>

- `and` → `True` सिर्फ़ तब जब **दोनों** sides `True` हों
- `or` → `True` जब **कम से कम एक** side `True` हो
- `not` → `True` को `False` और `False` को `True` कर देता है

</details>

---

### 7. Short-circuit evaluation क्या है? 🟡

<details>
<summary>👀 Answer देखें</summary>

जैसे ही answer पता चल जाता है, Python checking रोक देता है:
- `A and B` में, अगर `A` `False` है, तो `B` **कभी check नहीं होता**
- `A or B` में, अगर `A` `True` है, तो `B` **कभी check नहीं होता**

इससे आप safe checks लिख सकते हैं:
```python
if items and items[0] == "web-1":   # items[0] तभी check होगा जब list empty न हो
```

</details>

---

### 8. Truthy और falsy values क्या हैं? 🟡

<details>
<summary>👀 Answer देखें</summary>

`if` में हर value `True` या `False` की तरह behave करती है:
- **Falsy:** `False`, `None`, `0`, `0.0`, `""`, `[]`, `()`, `{}`
- **Truthy:** बाकी सब, जैसे `"no"`, `-1`, `[0]`

इसलिए `if my_list:` का मतलब है "अगर list empty नहीं है"।

</details>

---

### 9. `if env == "dev" or "prod":` हमेशा `True` क्यों होता है? 🔴

<details>
<summary>👀 Answer देखें</summary>

Python इसे `(env == "dev") or ("prod")` की तरह पढ़ता है। दूसरा part बस string `"prod"` है, जो non-empty है और इसलिए truthy है। Correct versions:
```python
if env == "dev" or env == "prod":
if env in ("dev", "prod"):
```

</details>

---

### 10. `==` और `is` में क्या difference है? 🔴

<details>
<summary>👀 Answer देखें</summary>

- `==` check करता है कि दो values **equal** हैं या नहीं
- `is` check करता है कि दो names memory में **same object** को point करते हैं या नहीं

```python
a = [1, 2]
b = [1, 2]
a == b    # True  (same values)
a is b    # False (दो अलग lists)
```
`is` सिर्फ़ `None` check करने के लिए use करें (`x is None`), और बाकी सब के लिए `==`।

</details>

---

### 11. कैसे check करें कि variable में कोई value नहीं है? 🟢

<details>
<summary>👀 Answer देखें</summary>

```python
if value is None:
```
`is None` use करें (`== None` नहीं), यह recommended style है और हमेशा correct होता है।

</details>

---

### 12. Conditional expression (ternary operator) क्या है? 🟡

<details>
<summary>👀 Answer देखें</summary>

One-line `if` जो दो values में से एक चुनता है:
```python
status = "FULL" if disk > 80 else "OK"
```
Format: `value_if_true if condition else value_if_false`। Simple choices के लिए अच्छा है, complex चीज़ों के लिए normal `if` use करें।

</details>

---

### 13. `50 <= cpu <= 90` का क्या मतलब है? 🟡

<details>
<summary>👀 Answer देखें</summary>

यह **chained comparison** है, और `50 <= cpu and cpu <= 90` के same है। यह check करता है कि `cpu` एक range के अंदर है या नहीं।

</details>

---

### 14. क्या `elif` conditions का order matter करता है? 🟡

<details>
<summary>👀 Answer देखें</summary>

हाँ। सिर्फ़ पहला `True` block run होता है। `cpu = 95` के साथ:
```python
if cpu > 50:   status = "NORMAL"     # पहले match होता है → गलत
elif cpu > 90: status = "CRITICAL"   # कभी नहीं पहुँचता
```
**सबसे strict** condition पहले रखें।

</details>

---

### 15. `pass` क्या करता है? 🟡

<details>
<summary>👀 Answer देखें</summary>

कुछ नहीं। जब Python को block चाहिए लेकिन आपके पास अभी लिखने को कुछ नहीं है, तब यह placeholder का काम करता है:
```python
if env == "dev":
    pass   # TODO: dev settings बाद में add करनी हैं
```

</details>

---

### 16. क्या Python में `switch` statement है? 🔴

<details>
<summary>👀 Answer देखें</summary>

Classic `switch` नहीं है। Python 3.10 से **`match` / `case`** है:
```python
match status_code:
    case 200:
        print("OK")
    case 404:
        print("Not found")
    case _:
        print("Other")
```
Simple checks के लिए ज़्यादातर code अभी भी `if` / `elif` use करता है।

</details>

---

### 17. कैसे check करें कि value allowed values की list में है? 🟢

<details>
<summary>👀 Answer देखें</summary>

```python
if region in ("ap-south-1", "us-east-1"):
if env not in VALID_ENVS:
```

</details>

---

## 🌍 Real-world scenario questions

### 18. CPU usage के हिसाब से तीन levels वाला alert कैसे लिखेंगे? 🟢

<details>
<summary>👀 Answer देखें</summary>

```python
if cpu > 90:
    level = "CRITICAL"
elif cpu > 75:
    level = "WARNING"
else:
    level = "OK"
```

</details>

### 19. API key जैसी कोई ज़रूरी setting missing हो तो script को रुकना चाहिए। Check कैसे करेंगे? 🟡

<details>
<summary>👀 Answer देखें</summary>

```python
if api_key is None or api_key == "":
    print("API key is missing")
```
Falsy values use करके छोटा version: `if not api_key:` (यह `None` और `""` दोनों cover करता है)।

</details>

### 20. AI कभी-कभी empty answer या सिर्फ़ spaces return करता है। इसे detect कैसे करेंगे? 🟡

<details>
<summary>👀 Answer देखें</summary>

```python
if not answer.strip():
    print("Empty answer, try again")
```
`strip()` spaces हटा देता है, और empty string falsy होती है।

</details>

### 21. सिर्फ़ high CPU वाले production servers के लिए alert कैसे भेजेंगे? 🟢

<details>
<summary>👀 Answer देखें</summary>

```python
if env == "prod" and cpu > 90:
    send_alert()
```

</details>

### 22. Short questions के लिए सस्ता AI model और लंबे questions के लिए बड़ा model कैसे चुनेंगे? 🟡

<details>
<summary>👀 Answer देखें</summary>

```python
model = "small-model" if len(question.split()) < 20 else "large-model"
```
छोटे models fast और सस्ते होते हैं, इसलिए easy questions पर इससे पैसे बचते हैं।

</details>
