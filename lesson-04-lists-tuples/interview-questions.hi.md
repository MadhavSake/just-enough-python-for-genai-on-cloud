# Lesson 04 — Interview Questions और Answers

🌐 [English](interview-questions.md) | **हिंदी** · ⬅️ [Lesson पर वापस](README.hi.md)

Levels: 🟢 Basic · 🟡 Intermediate · 🔴 Tricky

---

### 1. Python में list क्या है? 🟢

<details>
<summary>👀 Answer देखें</summary>

List items का एक **ordered, mutable** collection है, जो square brackets में लिखा जाता है:
```python
servers = ["web-1", "db-1", "cache-1"]
```
यह items को उसी order में रखती है जिसमें add किए गए, duplicates allow करती है, और change हो सकती है।

</details>

---

### 2. List और tuple में क्या difference है? 🟢

<details>
<summary>👀 Answer देखें</summary>

| | List | Tuple |
|---|---|---|
| Syntax | `[1, 2, 3]` | `(1, 2, 3)` |
| Mutable? | हाँ | नहीं |
| किसके लिए use करें | values जो change होती हैं | fixed values जो साथ में belong करती हैं |
| Speed / memory | थोड़ी slow, ज़्यादा memory | थोड़ा fast, कम memory |

</details>

---

### 3. "Mutable" का क्या मतलब है? क्या strings mutable हैं? 🟢

<details>
<summary>👀 Answer देखें</summary>

Mutable का मतलब है कि **बनने के बाद change हो सकता है**। Lists mutable हैं। Strings और tuples **immutable** हैं:
```python
servers[0] = "web-9"    # list के लिए OK
"abc"[0] = "x"          # string के लिए TypeError
```

</details>

---

### 4. `append()` और `extend()` में क्या difference है? 🟡

<details>
<summary>👀 Answer देखें</summary>

- `append(x)` `x` को **एक** item की तरह add करता है, भले ही `x` एक list हो
- `extend(x)` `x` का **हर item** add करता है

```python
a = [1]; a.append([2, 3])    # [1, [2, 3]]
b = [1]; b.extend([2, 3])    # [1, 2, 3]
```

</details>

---

### 5. `remove()`, `pop()` और `del` में क्या difference है? 🟡

<details>
<summary>👀 Answer देखें</summary>

| | किससे remove करता है | Item वापस देता है? | न मिले तो |
|---|---|---|---|
| `remove(value)` | value (first match) | नहीं | `ValueError` |
| `pop(index)` | position (default: last) | **हाँ** | `IndexError` |
| `del list[index]` | position (या slice) | नहीं | `IndexError` |

</details>

---

### 6. `sort()` और `sorted()` में क्या difference है? 🟡

<details>
<summary>👀 Answer देखें</summary>

- `list.sort()` list को **in place** sort करता है और `None` return करता है
- `sorted(list)` एक **new** sorted list return करता है और original को वैसा ही छोड़ देता है

`sorted()` tuples और strings पर भी काम करता है। दोनों `reverse=True` accept करते हैं।

</details>

---

### 7. `x = [3, 1, 2].sort()` से क्या मिलेगा? 🔴

<details>
<summary>👀 Answer देखें</summary>

`x` **`None`** होगा, क्योंकि `sort()` list को in place change करता है और कुछ return नहीं करता। इसकी जगह `x = sorted([3, 1, 2])` use करें।

</details>

---

### 8. यहाँ `b` change करने पर `a` भी क्यों change हो जाता है? 🔴

<details>
<summary>👀 Answer देखें</summary>

```python
a = [1, 2]
b = a
b.append(3)
print(a)    # [1, 2, 3]
```
`b = a` list को copy नहीं करता। दोनों names memory में **same list को refer करते हैं**। Copy बनाने के लिए `a.copy()`, `a[:]` या `list(a)` use करें।

</details>

---

### 9. Shallow copy और deep copy में क्या difference है? 🔴

<details>
<summary>👀 Answer देखें</summary>

- **Shallow copy** (`.copy()`, `[:]`) बाहर वाली list copy करती है, लेकिन अंदर की nested lists अभी भी **shared** रहती हैं
- **Deep copy** (`copy.deepcopy()`) सब कुछ copy करती है, nested lists भी

```python
import copy
a = [[1, 2], [3]]
b = a.copy()
b[0].append(99)
print(a)    # [[1, 2, 99], [3]]  ← अंदर की list shared है

c = copy.deepcopy(a)    # पूरी तरह independent
```

</details>

---

### 10. List का last item कैसे निकालें? Last 3? 🟢

<details>
<summary>👀 Answer देखें</summary>

```python
items[-1]     # last item
items[-3:]    # last 3 items
```

</details>

---

### 11. List को reverse कैसे करते हैं? 🟢

<details>
<summary>👀 Answer देखें</summary>

तीन तरीके:
```python
items.reverse()          # in place
items[::-1]              # new reversed list
list(reversed(items))    # new reversed list
```

</details>

---

### 12. किसी item की position कैसे पता करें? 🟢

<details>
<summary>👀 Answer देखें</summary>

`items.index(value)` first position return करता है। Value न हो तो `ValueError` आता है, इसलिए पहले `in` से check करें।

</details>

---

### 13. एक item वाला tuple कैसे बनाते हैं? 🔴

<details>
<summary>👀 Answer देखें</summary>

Comma लगाएँ: `("prod",)`। Comma के बिना `("prod")` बस brackets में लिखी एक string है।

</details>

---

### 14. Tuple unpacking क्या है? 🟡

<details>
<summary>👀 Answer देखें</summary>

एक line में tuple (या list) के हर item को उसके अपने variable में डालना:
```python
region, city = ("ap-south-1", "Mumbai")
```
Variables की count items की count के equal होनी चाहिए, वरना `ValueError` आता है।

</details>

---

### 15. क्या tuple में list हो सकती है? क्या वह list change हो सकती है? 🔴

<details>
<summary>👀 Answer देखें</summary>

हाँ, और हाँ। Tuple खुद change नहीं हो सकता (आप उसके items replace नहीं कर सकते), लेकिन उसके **अंदर का mutable object** फिर भी change हो सकता है:
```python
t = ("web", [1, 2])
t[1].append(3)    # काम करता है: ('web', [1, 2, 3])
t[1] = [9]        # TypeError
```

</details>

---

### 16. List की जगह tuple कब use करना चाहिए? 🟡

<details>
<summary>👀 Answer देखें</summary>

- जब values **change नहीं होनी चाहिए**: fixed settings जैसे `("dev", "staging", "prod")`
- जब values एक record की तरह **साथ में belong करती हों**: `(host, port)`, `(latitude, longitude)`
- जब इसे **dictionary key** की तरह use करना हो (lists keys नहीं बन सकतीं, यह आप आगे के lesson में देखेंगे)

</details>

---

### 17. Numbers की list का sum, minimum, maximum और average कैसे निकालें? 🟢

<details>
<summary>👀 Answer देखें</summary>

```python
sum(nums), min(nums), max(nums)
sum(nums) / len(nums)    # average
```

</details>

---

### 18. `sorted([3, "a", 1])` पर क्या होगा? 🔴

<details>
<summary>👀 Answer देखें</summary>

`TypeError: '<' not supported between instances of 'str' and 'int'`। Python text और numbers को compare नहीं कर सकता, इसलिए mixed lists sort नहीं हो सकतीं।

</details>

---

## 🌍 Real-world scenario questions

### 19. आपके पास monthly cloud costs की list है। सबसे महंगा month कैसे पता करेंगे? 🟡

<details>
<summary>👀 Answer देखें</summary>

सबसे बड़ी value निकालें, फिर उसकी position, और उस position से month names की list में से name लें:
```python
MONTHS[costs.index(max(costs))]
```

</details>

### 20. AI model सिर्फ़ limited text accept कर सकता है। सिर्फ़ latest 5 chat messages कैसे भेजेंगे? 🟡

<details>
<summary>👀 Answer देखें</summary>

```python
recent = chat_history[-5:]
prompt = "\n".join(recent)
```

</details>

### 21. Search 10 documents के relevance scores देती है। Best 3 कैसे रखेंगे? 🟢

<details>
<summary>👀 Answer देखें</summary>

```python
top_3 = sorted(scores, reverse=True)[:3]
```

</details>

### 22. आपने servers की "before" list रखी, फिर working list update की। बाद में दोनों lists में same changes दिखते हैं। क्या गलत हुआ? 🟡

<details>
<summary>👀 Answer देखें</summary>

"Before" list `before = servers` से बनाई गई थी, जो same list को point करती है। `before = servers.copy()` use करें।

</details>

### 23. Python data types के हिसाब से embedding क्या है? 🟢

<details>
<summary>👀 Answer देखें</summary>

**Floats की एक list** (अक्सर सैकड़ों या हज़ारों numbers), जो किसी text का meaning represent करती है। AI apps similar texts ढूँढने के लिए इन lists को compare करते हैं।

</details>
