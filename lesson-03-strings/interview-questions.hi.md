# Lesson 03 — Interview Questions और Answers

🌐 [English](interview-questions.md) | **हिंदी** · ⬅️ [Lesson पर वापस](README.hi.md)

Levels: 🟢 Basic · 🟡 Intermediate · 🔴 Tricky

---

### 1. Python में string क्या है? 🟢

<details>
<summary>👀 Answer देखें</summary>

String (`str`) characters की एक sequence है, यानी single, double या triple quotes के अंदर लिखा text:
```python
"hello"   'hello'   """hello"""
```

</details>

---

### 2. Single, double और triple quotes में क्या difference है? 🟢

<details>
<summary>👀 Answer देखें</summary>

Single और double quotes same हैं। जिस text में एक type का quote हो, उसके लिए दूसरा use करें: `"It's ok"`।
Triple quotes (`"""..."""` या `'''...'''`) से text **कई lines** में लिखा जा सकता है, और ये docstrings के लिए भी use होते हैं।

</details>

---

### 3. "Strings immutable हैं" का क्या मतलब है? 🟡

<details>
<summary>👀 Answer देखें</summary>

एक बार बनने के बाद string **change नहीं हो सकती**। `upper()` या `replace()` जैसे methods एक **new** string return करते हैं:
```python
s = "hello"
s.upper()      # "HELLO" return करता है, लेकिन s अभी भी "hello" है
s[0] = "H"     # TypeError
```
"Change" करने के लिए new string store करें: `s = s.upper()`।

</details>

---

### 4. Indexing क्या है? Negative index का क्या मतलब है? 🟢

<details>
<summary>👀 Answer देखें</summary>

Indexing से position के हिसाब से एक character मिलता है। Positions `0` से start होती हैं। Negative indexes end से count करते हैं:
```python
s = "PYTHON"
s[0]    # 'P'
s[-1]   # 'N'  (last)
s[-2]   # 'O'
```

</details>

---

### 5. Slicing `s[start:end:step]` explain करें। 🟢

<details>
<summary>👀 Answer देखें</summary>

यह string का एक part return करता है। `start` included है, `end` excluded है, और `step` बताता है कि कितने characters jump करने हैं:
```python
s = "PYTHON"
s[1:4]    # 'YTH'
s[:2]     # 'PY'
s[::2]    # 'PTO'
```

</details>

---

### 6. String को reverse कैसे करते हैं? 🟢

<details>
<summary>👀 Answer देखें</summary>

```python
"PYTHON"[::-1]    # 'NOHTYP'
```

</details>

---

### 7. Length से आगे slice करने पर क्या होता है? और index करने पर? 🔴

<details>
<summary>👀 Answer देखें</summary>

- **Slicing** कभी fail नहीं होती, बस end पर रुक जाती है: `"abc"[0:100]` → `'abc'`
- **Indexing** fail होती है: `"abc"[100]` → `IndexError: string index out of range`

</details>

---

### 8. `strip()`, `lstrip()` और `rstrip()` में क्या difference है? 🟢

<details>
<summary>👀 Answer देखें</summary>

- `strip()` **दोनों ends** से whitespace हटाता है
- `lstrip()` सिर्फ़ **left** से
- `rstrip()` सिर्फ़ **right** से

ये specific characters भी हटा सकते हैं: `"--hi--".strip("-")` → `'hi'`।

</details>

---

### 9. `find()` और `index()` में क्या difference है? 🟡

<details>
<summary>👀 Answer देखें</summary>

दोनों पहले match की position return करते हैं। अगर text **नहीं मिला**:
- `find()` `-1` return करता है
- `index()` `ValueError` देता है

जब "not found" normal हो तब `find()`, और जब ऐसा कभी नहीं होना चाहिए तब `index()` use करें।

</details>

---

### 10. कैसे check करें कि string में कोई word है? 🟢

<details>
<summary>👀 Answer देखें</summary>

`in` use करें:
```python
"error" in "disk error"    # True
```
यह case-sensitive है, इसलिए case-insensitive check के लिए: `"error" in text.lower()`।

</details>

---

### 11. `split()` क्या return करता है? `split()` और `split(" ")` में क्या difference है? 🔴

<details>
<summary>👀 Answer देखें</summary>

`split()` strings की एक **list** return करता है।
- बिना argument वाला `split()` **किसी भी whitespace** पर split करता है और extra spaces ignore करता है
- `split(" ")` **हर एक space** पर split करता है, इसलिए extra spaces से empty strings बनती हैं

```python
"a  b".split()       # ['a', 'b']
"a  b".split(" ")    # ['a', '', 'b']
```

</details>

---

### 12. `join()` क्या करता है? Syntax `"-".join(items)` ऐसा क्यों है? 🟡

<details>
<summary>👀 Answer देखें</summary>

`join()` strings की list को एक string में जोड़ता है, बीच में separator लगाकर:
```python
"-".join(["prod", "api", "logs"])    # 'prod-api-logs'
```
`join` **separator** string का method है, इसीलिए separator पहले आता है। सारे items strings होने चाहिए, `"-".join(["a", 1])` पर `TypeError` आता है।

</details>

---

### 13. `upper()`, `title()` और `capitalize()` में क्या difference है? 🟢

<details>
<summary>👀 Answer देखें</summary>

```python
"alex johnson".upper()        # 'ALEX JOHNSON'
"alex johnson".title()        # 'Alex Johnson'
"alex johnson".capitalize()   # 'Alex johnson'
```

</details>

---

### 14. Escape character क्या है? कुछ examples बताइए। 🟢

<details>
<summary>👀 Answer देखें</summary>

Backslash `\` के बाद आने वाला character, जिसका special meaning होता है: `\n` (new line), `\t` (tab), `\"` (double quote), `\'` (single quote), `\\` (backslash)।

</details>

---

### 15. Raw string क्या है? इसे कब use करेंगे? 🟡

<details>
<summary>👀 Answer देखें</summary>

Quotes से पहले `r` वाली string, जिसमें backslashes normal characters की तरह रहते हैं:
```python
r"C:\new\test"    # backslashes जैसे हैं वैसे रहते हैं
```
**Windows paths** और **regular expressions** के लिए use होती है, जिनमें बहुत सारे backslashes होते हैं।

</details>

---

### 16. कैसे check करें कि string में सिर्फ़ digits हैं? क्या `"12.5".isdigit()` `True` return करता है? 🔴

<details>
<summary>👀 Answer देखें</summary>

`isdigit()` use करें। `"12.5".isdigit()` **`False`** return करता है, क्योंकि `.` digit नहीं है, और `"-5".isdigit()` भी `False` है।
Decimal number check करने के लिए `float(text)` try करें (errors को `try`/`except` से handle करना आगे के lesson में सीखेंगे)।

</details>

---

### 17. Text बनाने के लिए `+` और f-strings में क्या difference है? 🟡

<details>
<summary>👀 Answer देखें</summary>

`+` सिर्फ़ strings जोड़ता है, इसलिए numbers को `str()` से convert करना पड़ता है। f-strings अपने आप convert करती हैं और ज़्यादा readable हैं:
```python
"Total: " + str(5)    # काम करता है, लेकिन पढ़ने में मुश्किल
f"Total: {5}"         # preferred
```
कई steps में `+` से लंबी string बनाना slow भी होता है। बहुत सारे pieces हों तो `"".join(pieces)` use करें।

</details>

---

### 18. Strings के साथ `*` कैसे काम करता है? 🟢

<details>
<summary>👀 Answer देखें</summary>

यह string को repeat करता है:
```python
"-" * 10     # '----------'
"ab" * 3     # 'ababab'
```

</details>

---

## 🌍 Real-world scenario questions

### 19. आपके पास ARN `arn:aws:s3:::my-bucket` है। Bucket name कैसे निकालेंगे? 🟡

<details>
<summary>👀 Answer देखें</summary>

```python
arn = "arn:aws:s3:::my-bucket"
arn.split(":")[-1]     # 'my-bucket'
```
`[-1]` last piece लेता है, जो बीच में empty pieces होने पर भी काम करता है।

</details>

### 20. आपका code `if "ERROR" in log_line` check करता है, लेकिन कुछ errors miss हो जाते हैं। क्यों? 🟡

<details>
<summary>👀 Answer देखें</summary>

शायद कुछ lines में `"error"` या `"Error"` लिखा है। `in` case-sensitive है। पहले normalize करें:
```python
"error" in log_line.lower()
```

</details>

### 21. AI model `"  Yes\n"` return करता है। आपका check `answer == "Yes"` `False` आता है। Fix कैसे करेंगे? 🟡

<details>
<summary>👀 Answer देखें</summary>

Answer में extra spaces और new line है। पहले clean करें:
```python
answer.strip() == "Yes"
```
और भी safe: `answer.strip().lower() == "yes"`।

</details>

### 22. User के दिए app name `"  My Cool App "` को valid cloud resource name में कैसे बदलेंगे? 🟢

<details>
<summary>👀 Answer देखें</summary>

```python
"  My Cool App ".strip().lower().replace(" ", "-")    # 'my-cool-app'
```

</details>

### 23. Account ID `"123456789012"` के सिर्फ़ last 4 digits कैसे दिखाएँगे? 🔴

<details>
<summary>👀 Answer देखें</summary>

```python
account_id = "123456789012"
"*" * (len(account_id) - 4) + account_id[-4:]    # '********9012'
```
इसमें repetition, `len()` और slicing use हुए हैं। Logs और dashboards में sensitive IDs ऐसे ही hide किए जाते हैं।

</details>
