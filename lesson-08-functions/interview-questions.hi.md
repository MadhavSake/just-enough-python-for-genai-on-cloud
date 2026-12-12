# Lesson 08 — Interview Questions और Answers

🌐 [English](interview-questions.md) | **हिंदी** · ⬅️ [Lesson पर वापस](README.hi.md)

Levels: 🟢 Basic · 🟡 Intermediate · 🔴 Tricky

---

### 1. Function क्या है? Functions क्यों use करें? 🟢

<details>
<summary>👀 Answer देखें</summary>

Function `def` से define किया गया एक named, reusable code block है। Benefits:
- **Reuse**: एक बार लिखें, कई बार call करें
- **Maintainability**: bug एक ही जगह fix करें
- **Readability**: अच्छा name बताता है कि code क्या करता है
- **Testing**: छोटे functions को अलग से test करना easy होता है

</details>

---

### 2. Parameter और argument में क्या difference है? 🟢

<details>
<summary>👀 Answer देखें</summary>

- **Parameter** function definition में लिखा name है: `def greet(name):`
- **Argument** call करते समय pass की गई actual value है: `greet("Asha")`

</details>

---

### 3. `print` और `return` में क्या difference है? 🟢

<details>
<summary>👀 Answer देखें</summary>

`print` screen पर कुछ दिखाता है और कुछ वापस नहीं देता (`None`)। `return` caller को value वापस भेजता है, ताकि उसे store और use किया जा सके। जो function सिर्फ़ print करता है, उसे calculations में use नहीं कर सकते।

</details>

---

### 4. अगर function में `return` statement न हो तो वह क्या return करता है? 🟢

<details>
<summary>👀 Answer देखें</summary>

`None`।

</details>

---

### 5. क्या function एक से ज़्यादा values return कर सकता है? 🟢

<details>
<summary>👀 Answer देखें</summary>

हाँ, Python उन्हें एक **tuple** की तरह return करता है, जिसे आप unpack कर सकते हैं:
```python
def min_max(v):
    return min(v), max(v)

low, high = min_max([3, 9, 1])
```

</details>

---

### 6. Default arguments क्या हैं? 🟢

<details>
<summary>👀 Answer देखें</summary>

ऐसे parameters जिनकी value तब use होती है जब caller कोई value pass नहीं करता: `def f(count=1):`। Defaults वाले parameters बिना defaults वाले parameters के बाद आने चाहिए।

</details>

---

### 7. Keyword arguments क्या हैं? 🟢

<details>
<summary>👀 Answer देखें</summary>

Name के साथ pass किए गए arguments: `f(count=3, name="web")`। Order matter नहीं करता, और calls पढ़ने में easy हो जाती हैं।

</details>

---

### 8. Mutable default argument problem क्या है? 🔴

<details>
<summary>👀 Answer देखें</summary>

Default value **एक बार** बनती है, जब function define होता है, हर call पर नहीं। `[]` जैसा mutable default सभी calls में share होता है:
```python
def add(item, items=[]):
    items.append(item)
    return items

add("a")    # ['a']
add("b")    # ['a', 'b']  ← surprise!
```
Fix: `None` use करें और list अंदर बनाएँ:
```python
def add(item, items=None):
    items = items or []
```

</details>

---

### 9. Scope क्या है? LEGB rule क्या है? 🟡

<details>
<summary>👀 Answer देखें</summary>

Scope का मतलब है कि variable कहाँ दिख सकता है। Python names को इस order में ढूँढता है, **LEGB**:
1. **L**ocal: current function के अंदर
2. **E**nclosing: बाहर वाले function के अंदर (nested functions के लिए)
3. **G**lobal: file का top level
4. **B**uilt-in: `print`, `len` जैसे names

</details>

---

### 10. यह code `UnboundLocalError` क्यों देता है? 🔴

<details>
<summary>👀 Answer देखें</summary>

```python
count = 0
def inc():
    count = count + 1
```
क्योंकि `count` को function के अंदर assign किया गया है, Python उसे पूरे function के लिए **local** मानता है। फिर `count + 1` local `count` को value मिलने से पहले read करने की कोशिश करता है। Fix: उसे parameter की तरह pass करें और नई value return करें (या कभी-कभार `global count` use करें)।

</details>

---

### 11. `global` keyword क्या है? क्या इसे use करना चाहिए? 🟡

<details>
<summary>👀 Answer देखें</summary>

Function के अंदर `global x` लिखने से global variable change कर सकते हैं। यह काम करता है, लेकिन आम तौर पर इससे बचते हैं, क्योंकि तब कोई भी function shared state बदल सकता है और bugs track करना मुश्किल हो जाता है। Parameters और `return` को prefer करें।

</details>

---

### 12. `*args` और `**kwargs` क्या हैं? 🟡

<details>
<summary>👀 Answer देखें</summary>

- `*args` extra **positional** arguments को एक **tuple** में collect करता है
- `**kwargs` extra **keyword** arguments को एक **dict** में collect करता है

```python
def f(*args, **kwargs):
    print(args, kwargs)

f(1, 2, env="prod")    # (1, 2) {'env': 'prod'}
```

</details>

---

### 13. Function call करते समय `*` और `**` क्या करते हैं? 🟡

<details>
<summary>👀 Answer देखें</summary>

ये **unpack** करते हैं:
```python
f(*[1, 2])              # f(1, 2) के same
f(**{"a": 1, "b": 2})   # f(a=1, b=2) के same
```

</details>

---

### 14. Lambda function क्या है? इसे कब use करेंगे? 🟢

<details>
<summary>👀 Answer देखें</summary>

एक expression में लिखा छोटा anonymous function: `lambda x: x * 2`। ज़्यादातर `sorted()`, `max()` या `min()` के छोटे `key=` की तरह use होता है:
```python
sorted(items, key=lambda item: item["score"])
```
इससे लंबी किसी भी चीज़ के लिए `def` use करें।

</details>

---

### 15. Type hints क्या हैं? क्या Python इन्हें enforce करता है? 🟡

<details>
<summary>👀 Answer देखें</summary>

Annotations जो expected types बताते हैं: `def f(x: int) -> str:`। Python runtime पर इन्हें enforce **नहीं** करता, `f("hello")` फिर भी run होगा। ये पढ़ने वालों, editors (auto-complete, warnings) और `mypy` जैसे tools की मदद करते हैं, ताकि code run करने से पहले bugs मिल जाएँ।

</details>

---

### 16. Docstring क्या है? 🟢

<details>
<summary>👀 Answer देखें</summary>

`def` line के ठीक नीचे triple quotes में लिखी string, जो बताती है कि function क्या करता है। `help(func)` और editors इसे दिखाते हैं।

</details>

---

### 17. क्या Python में functions "first-class objects" हैं? इसका क्या मतलब है? 🔴

<details>
<summary>👀 Answer देखें</summary>

हाँ। Functions बाकी values जैसे ही हैं: आप उन्हें variables में store कर सकते हैं, lists या dicts में रख सकते हैं, arguments की तरह pass कर सकते हैं, और दूसरे functions से return कर सकते हैं:
```python
actions = {"start": start_server, "stop": stop_server}
actions["start"]("web-1")
```

</details>

---

### 18. "Pure function" का क्या मतलब है? 🔴

<details>
<summary>👀 Answer देखें</summary>

ऐसा function जो (1) same input पर हमेशा same output देता है और (2) अपने बाहर कुछ भी change नहीं करता (globals नहीं, printing नहीं, files नहीं)। Pure functions को test और reuse करना सबसे easy है। `monthly_cost(price, hours)` pure है; alert भेजने वाला function pure नहीं है।

</details>

---

## 🌍 Real-world scenario questions

### 19. आपने same cost formula 5 जगह copy-paste किया और उसमें bug मिला। आपको क्या करना चाहिए था? 🟢

<details>
<summary>👀 Answer देखें</summary>

Formula को एक function में रखना चाहिए था, जैसे `monthly_cost(price, count=1)`, और उसे पाँचों जगह से call करना चाहिए था। तब fix एक ही बार करना पड़ता।

</details>

### 20. AI model call करने वाला function कैसे design करेंगे ताकि callers कोई भी extra settings pass कर सकें? 🟡

<details>
<summary>👀 Answer देखें</summary>

ज़रूरी चीज़ों के लिए fixed parameters और बाकी के लिए `**kwargs` use करें:
```python
def ask_ai(question: str, model: str = "small-model", **options) -> str:
    request = {"model": model, "messages": [{"role": "user", "content": question}], **options}
    ...
```

</details>

### 21. आपका function `def chat(msg, history=[])` से chat history बनाता है, और users को एक-दूसरे के messages दिखते हैं। क्यों? 🔴

<details>
<summary>👀 Answer देखें</summary>

Default list हर call में share होती है (mutable default problem), इसलिए सारे users same list में append करते हैं। `history=None` use करें और function के अंदर new list बनाएँ।

</details>

### 22. Validation function को errors print करने चाहिए या return? 🟡

<details>
<summary>👀 Answer देखें</summary>

**Return** करने चाहिए (जैसे error messages की list, या `True`/`False`)। फिर caller decide करता है कि क्या करना है: print, log, deployment रोकना, या alert भेजना। Return करने से function reusable और test करने में easy रहता है।

</details>
