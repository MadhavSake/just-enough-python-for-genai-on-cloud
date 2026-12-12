# Lesson 06 — Interview Questions और Answers

🌐 [English](interview-questions.md) | **हिंदी** · ⬅️ [Lesson पर वापस](README.hi.md)

Levels: 🟢 Basic · 🟡 Intermediate · 🔴 Tricky

---

### 1. Loop क्या है? Python में कौन से loops हैं? 🟢

<details>
<summary>👀 Answer देखें</summary>

Loop code के एक block को repeat करता है। Python में दो loops हैं:
- `for`: किसी sequence (list, tuple, string, range...) के हर item के लिए एक बार repeat करता है
- `while`: जब तक condition `True` है, तब तक repeat करता है

</details>

---

### 2. `for` कब use करें और `while` कब? 🟢

<details>
<summary>👀 Answer देखें</summary>

- `for` तब use करें जब आपके पास collection हो या पता हो कि कितनी बार repeat करना है
- `while` तब use करें जब **कुछ होने तक** repeat करना हो और count पहले से पता न हो (जैसे connection काम करने तक retry करना)

</details>

---

### 3. `range(2, 10, 3)` क्या देता है? 🟢

<details>
<summary>👀 Answer देखें</summary>

`2, 5, 8`। यह 2 से start होता है, 10 से **पहले** रुकता है, और 3 के step से आगे बढ़ता है।

</details>

---

### 4. `break` और `continue` में क्या difference है? 🟢

<details>
<summary>👀 Answer देखें</summary>

- `break` loop से पूरी तरह बाहर निकल जाता है
- `continue` current round का बाकी हिस्सा skip करके अगले item पर चला जाता है

</details>

---

### 5. Loop का `else` clause क्या है? 🔴

<details>
<summary>👀 Answer देखें</summary>

Loop के साथ `else` block हो सकता है। यह सिर्फ़ तब run होता है जब loop **normally** पूरा हुआ हो, यानी `break` नहीं हुआ:
```python
for s in servers:
    if s == "db-1":
        break
else:
    print("db-1 not found")
```
"Search करो और न मिले तो" वाले logic के लिए useful है।

</details>

---

### 6. `enumerate()` क्या करता है? 🟢

<details>
<summary>👀 Answer देखें</summary>

Loop चलाते समय index और item दोनों देता है:
```python
for i, name in enumerate(["a", "b"], start=1):
    print(i, name)    # 1 a, 2 b
```
यह `for i in range(len(items)):` से ज़्यादा clean है।

</details>

---

### 7. `zip()` क्या करता है? अगर lists की length अलग हो तो? 🟡

<details>
<summary>👀 Answer देखें</summary>

`zip()` दो या ज़्यादा lists के items के pairs बनाता है:
```python
list(zip(["a", "b"], [1, 2]))    # [('a', 1), ('b', 2)]
```
Lengths अलग हों तो `zip` **सबसे छोटी list पर रुक जाता है**, और extra items बिना किसी warning के ignore हो जाते हैं।

</details>

---

### 8. List comprehension क्या है? 🟢

<details>
<summary>👀 Answer देखें</summary>

किसी दूसरी sequence से एक line में list बनाने का छोटा तरीका:
```python
squares = [n * n for n in range(5)]          # [0, 1, 4, 9, 16]
evens = [n for n in range(10) if n % 2 == 0]
```
Format: `[expression for item in sequence if condition]`।

</details>

---

### 9. List comprehension कब use नहीं करनी चाहिए? 🟡

<details>
<summary>👀 Answer देखें</summary>

जब logic complex हो (कई conditions, nested loops, या printing और requests भेजने जैसे side effects)। Normal loop पढ़ने और debug करने में easy होता है। Comprehensions **list बनाने** के लिए हैं, actions चलाने के लिए नहीं।

</details>

---

### 10. List पर loop चलाते समय उसे modify करने पर क्या होता है? 🔴

<details>
<summary>👀 Answer देखें</summary>

Items **skip** हो सकते हैं, क्योंकि loop आगे बढ़ते समय positions shift हो जाती हैं:
```python
nums = [1, 2, 2, 3]
for n in nums:
    if n == 2:
        nums.remove(n)
print(nums)    # [1, 2, 3]  ← एक 2 बच गया
```
Fix: new list बनाएँ (`[n for n in nums if n != 2]`) या copy पर loop चलाएँ (`for n in nums.copy():`)।

</details>

---

### 11. Infinite loop क्या है? इससे कैसे बचें? 🟡

<details>
<summary>👀 Answer देखें</summary>

ऐसा loop जिसकी condition कभी `False` नहीं होती, इसलिए वह हमेशा चलता रहता है। इससे बचने के तरीके:
- `while` loop के अंदर loop variable change करें (`count -= 1`)
- maximum tries की limit रखें (`while attempt <= MAX_RETRIES`)
- goal पूरा होते ही `break` use करें

चल रहे infinite loop को **Ctrl + C** से रोकें।

</details>

---

### 12. `for i in len(items):` fail क्यों होता है? 🟡

<details>
<summary>👀 Answer देखें</summary>

`len()` एक number return करता है, और एक अकेले number पर loop नहीं चल सकता: `TypeError: 'int' object is not iterable`। `range(len(items))` use करें, या उससे भी बेहतर, सीधे items पर loop चलाएँ।

</details>

---

### 13. `+=` का क्या मतलब है? 🟢

<details>
<summary>👀 Answer देखें</summary>

यह shortcut है: `total += x` का मतलब `total = total + x`। यह strings और lists के साथ भी काम करता है: `text += "!"`, `items += [4]`।

</details>

---

### 14. List पर उल्टे order में loop कैसे चलाएँ? 🟢

<details>
<summary>👀 Answer देखें</summary>

```python
for item in reversed(items):
for item in items[::-1]:
```

</details>

---

### 15. Size n की दो lists पर nested loop की time complexity क्या है? 🔴

<details>
<summary>👀 Answer देखें</summary>

**O(n²)**: बाहर के n items में से हर एक के लिए अंदर का loop n बार चलता है। 1,000 items पर यह 1,000,000 rounds होते हैं। बड़े data पर nested loops जल्दी slow हो जाते हैं।

</details>

---

### 16. Loop के अंदर `pass` किसलिए use होता है? 🟢

<details>
<summary>👀 Answer देखें</summary>

`pass` कुछ नहीं करता। जब loop body ज़रूरी हो लेकिन अभी code न हो, तब यह placeholder का काम करता है:
```python
for server in servers:
    pass    # TODO
```

</details>

---

### 17. List comprehension और generator expression में क्या difference है? 🔴

<details>
<summary>👀 Answer देखें</summary>

- `[x * 2 for x in data]` **पूरी list एक साथ memory में** बनाता है
- `(x * 2 for x in data)` एक **generator** बनाता है, जो ज़रूरत पड़ने पर एक बार में एक value देता है

बहुत बड़े data के लिए generators memory बचाते हैं: `sum(x * 2 for x in data)`।

</details>

---

## 🌍 Real-world scenario questions

### 18. API call को 3 बार तक retry कैसे करेंगे? 🟡

<details>
<summary>👀 Answer देखें</summary>

```python
MAX_RETRIES = 3
for attempt in range(1, MAX_RETRIES + 1):
    result = call_api()
    if result == "success":
        break
else:
    print("All retries failed")
```

</details>

### 19. आपके पास 10,000 documents की list है, लेकिन AI API एक request में सिर्फ़ 100 accept करती है। इन्हें कैसे भेजेंगे? 🟡

<details>
<summary>👀 Answer देखें</summary>

Step वाले `range` और slicing से **batches** में loop चलाएँ:
```python
BATCH = 100
for start in range(0, len(docs), BATCH):
    batch = docs[start:start + BATCH]
    send(batch)
```

</details>

### 20. एक file में numbers text के रूप में हैं, और कुछ invalid हैं। Valid numbers का total कैसे निकालेंगे? 🟡

<details>
<summary>👀 Answer देखें</summary>

```python
total = 0
for value in values:
    if not value.isdigit():
        continue
    total += int(value)
```

</details>

### 21. कितनी log lines errors हैं, यह कैसे count करेंगे? 🟢

<details>
<summary>👀 Answer देखें</summary>

```python
error_count = 0
for line in logs:
    if "ERROR" in line:
        error_count += 1
```
या एक line में: `sum(1 for line in logs if "ERROR" in line)`।

</details>

### 22. RAG में chunking क्या है, और overlap क्यों use करते हैं? 🔴

<details>
<summary>👀 Answer देखें</summary>

**Chunking** लंबे document को छोटे pieces में divide करता है, ताकि हर piece AI model की limit में fit हो और अलग से search हो सके। **Overlap** पिछले chunk का थोड़ा हिस्सा अगले chunk की शुरुआत में repeat करता है, ताकि chunk की boundary पर कटा हुआ sentence कम से कम एक chunk में पूरा मिले:
```python
for start in range(0, len(text), CHUNK_SIZE - OVERLAP):
    chunk = text[start:start + CHUNK_SIZE]
```

</details>
