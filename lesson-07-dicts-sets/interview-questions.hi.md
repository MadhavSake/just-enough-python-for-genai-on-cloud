# Lesson 07 — Interview Questions और Answers

🌐 [English](interview-questions.md) | **हिंदी** · ⬅️ [Lesson पर वापस](README.hi.md)

Levels: 🟢 Basic · 🟡 Intermediate · 🔴 Tricky

---

### 1. Python में dictionary क्या है? 🟢

<details>
<summary>👀 Answer देखें</summary>

Dictionary (`dict`) **key: value** pairs store करती है। Values को key से ढूँढते हैं, position से नहीं:
```python
server = {"name": "web-1", "cpu": 72.5}
server["name"]    # 'web-1'
```
Python 3.7 से dicts उसी order को याद रखती हैं जिसमें keys add की गई थीं।

</details>

---

### 2. `d["key"]` और `d.get("key")` में क्या difference है? 🟢

<details>
<summary>👀 Answer देखें</summary>

- `d["key"]` key missing हो तो **`KeyError`** देता है
- `d.get("key")` **`None`** return करता है (या आपकी दी हुई default value: `d.get("key", 0)`)

जब key का missing होना normal हो, तब `get()` use करें।

</details>

---

### 3. Dictionary keys किन types की हो सकती हैं? 🟡

<details>
<summary>👀 Answer देखें</summary>

सिर्फ़ **hashable** (immutable) types: strings, numbers, tuples (immutable values वाले), `True`/`False`। Lists, dicts और sets keys नहीं बन सकते, इन पर `TypeError: unhashable type` आता है। Values किसी भी type की हो सकती हैं।

</details>

---

### 4. Same key दो बार use करने पर क्या होता है? 🟢

<details>
<summary>👀 Answer देखें</summary>

**Last value जीतती है**, बिना किसी warning के:
```python
{"env": "dev", "env": "prod"}    # {'env': 'prod'}
```

</details>

---

### 5. Dictionary पर loop कैसे चलाते हैं? 🟢

<details>
<summary>👀 Answer देखें</summary>

```python
for key in d:                    # सिर्फ़ keys
for value in d.values():         # सिर्फ़ values
for key, value in d.items():     # दोनों (सबसे common)
```

</details>

---

### 6. दो dictionaries को merge कैसे करते हैं? 🟡

<details>
<summary>👀 Answer देखें</summary>

```python
merged = a | b          # Python 3.9+, new dict
merged = {**a, **b}     # पुराना syntax, new dict
a.update(b)             # a को in place change करता है
```
हर case में, अगर key दोनों में है तो **`b` की value जीतती है**।

</details>

---

### 7. हर item कितनी बार आया, यह कैसे count करें? 🟡

<details>
<summary>👀 Answer देखें</summary>

```python
counts = {}
for item in items:
    counts[item] = counts.get(item, 0) + 1
```
Standard library में `collections.Counter(items)` भी है, जो यह काम आपके लिए कर देता है।

</details>

---

### 8. Set क्या है? यह list से कैसे अलग है? 🟢

<details>
<summary>👀 Answer देखें</summary>

| | List | Set |
|---|---|---|
| Duplicates | allowed | **हट जाते हैं** |
| Order | रहता है | **कोई order नहीं** |
| Indexing (`x[0]`) | हाँ | **नहीं** |
| `in` check की speed | बड़ी lists पर slow | **बहुत fast** |

</details>

---

### 9. List से duplicates कैसे हटाएँ? 🟢

<details>
<summary>👀 Answer देखें</summary>

```python
unique = list(set(items))             # order खो जाता है
unique = list(dict.fromkeys(items))   # original order रहता है
```

</details>

---

### 10. Union, intersection और difference क्या हैं? 🟢

<details>
<summary>👀 Answer देखें</summary>

```python
a | b    # union: a या b में
a & b    # intersection: दोनों में
a - b    # difference: a में है लेकिन b में नहीं
a ^ b    # symmetric difference: किसी एक में, दोनों में नहीं
```

</details>

---

### 11. Set पर `remove()` और `discard()` में क्या difference है? 🟢

<details>
<summary>👀 Answer देखें</summary>

दोनों item remove करते हैं। Item **missing** हो तो `remove()` `KeyError` देता है, और `discard()` कुछ नहीं करता।

</details>

---

### 12. Empty set कैसे बनाते हैं? 🔴

<details>
<summary>👀 Answer देखें</summary>

`set()`। `{}` लिखने से empty **dict** बनती है, set नहीं।

</details>

---

### 13. `x in my_set` check करना `x in my_list` से fast क्यों है? 🔴

<details>
<summary>👀 Answer देखें</summary>

Sets (और dict keys) **hash table** use करते हैं: Python calculate करता है कि value कहाँ होनी चाहिए और सीधे वहाँ पहुँच जाता है, size चाहे जितना हो, speed लगभग same रहती है (**O(1)**)। List को items एक-एक करके check करने पड़ते हैं (**O(n)**)। बड़े data या बार-बार checks के लिए set use करें।

</details>

---

### 14. Dictionary comprehension क्या है? 🟡

<details>
<summary>👀 Answer देखें</summary>

एक line में dict बनाने का तरीका:
```python
squares = {n: n * n for n in range(4)}           # {0: 0, 1: 1, 2: 4, 3: 9}
busy = {k: v for k, v in cpu.items() if v > 80}
```

</details>

---

### 15. सबसे बड़ी value वाली key कैसे ढूँढें? 🟡

<details>
<summary>👀 Answer देखें</summary>

```python
max(d, key=d.get)
```
और keys को value के हिसाब से sort करने के लिए: `sorted(d, key=d.get, reverse=True)`।

</details>

---

### 16. Dict पर loop चलाते समय उसे change करने पर क्या होता है? 🔴

<details>
<summary>👀 Answer देखें</summary>

Loop के दौरान keys add या remove करने पर `RuntimeError: dictionary changed size during iteration` आता है। Copy पर loop चलाएँ (`for k in list(d):`) या comprehension से new dict बनाएँ। पहले से मौजूद keys की **values** change करना ठीक है।

</details>

---

### 17. क्या dict पर `copy()` उसके अंदर की nested lists को भी copy करता है? 🔴

<details>
<summary>👀 Answer देखें</summary>

नहीं, `.copy()` एक **shallow copy** है। Nested lists/dicts अभी भी shared रहती हैं। पूरी तरह independent copy के लिए `copy.deepcopy(d)` use करें।

</details>

---

### 18. `dict(zip(keys, values))` क्या करता है? 🟢

<details>
<summary>👀 Answer देखें</summary>

दो lists के pairs बनाकर dict बनाता है:
```python
dict(zip(["a", "b"], [1, 2]))    # {'a': 1, 'b': 2}
```

</details>

---

## 🌍 Real-world scenario questions

### 19. AI chat APIs को conversation किस format में चाहिए? 🟢

<details>
<summary>👀 Answer देखें</summary>

**Dicts की list**, जिसमें हर dict में `role` और `content` हो:
```python
messages = [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "Hello"},
]
```
`system` AI का behaviour set करता है, `user` person है, और `assistant` AI का reply है।

</details>

### 20. Resource में कौन से required tags missing हैं, यह कैसे पता करेंगे? 🟡

<details>
<summary>👀 Answer देखें</summary>

Tag keys पर set difference use करें:
```python
missing = REQUIRED_TAGS - set(resource["tags"])
```

</details>

### 21. Default settings को environment-specific settings के साथ कैसे combine करेंगे? 🟡

<details>
<summary>👀 Answer देखें</summary>

```python
config = DEFAULTS | PROD_OVERRIDES
```
Production की values defaults को replace करती हैं, बाकी सब अपनी default value रखता है।

</details>

### 22. AI response `{"usage": {"input_tokens": 52, "output_tokens": 9}}` है। कोई field missing हो तब भी total tokens safely कैसे निकालेंगे? 🔴

<details>
<summary>👀 Answer देखें</summary>

```python
usage = response.get("usage", {})
total = usage.get("input_tokens", 0) + usage.get("output_tokens", 0)
```
Sensible defaults के साथ `get()` को chain करने से, API कोई field छोड़ दे तब भी `KeyError` नहीं आता।

</details>

### 23. Servers की list से हर region की cloud cost का total कैसे निकालेंगे? 🟡

<details>
<summary>👀 Answer देखें</summary>

```python
cost_by_region = {}
for s in servers:
    cost_by_region[s["region"]] = cost_by_region.get(s["region"], 0) + s["cost"]
```

</details>
