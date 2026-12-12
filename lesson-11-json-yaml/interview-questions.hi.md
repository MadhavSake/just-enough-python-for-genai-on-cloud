# Lesson 11 — Interview Questions और Answers

🌐 [English](interview-questions.md) | **हिंदी** · ⬅️ [Lesson पर वापस](README.hi.md)

Levels: 🟢 Basic · 🟡 Intermediate · 🔴 Tricky

---

### 1. JSON क्या है? यह इतना ज़्यादा क्यों use होता है? 🟢

<details>
<summary>👀 Answer देखें</summary>

JSON (JavaScript Object Notation) structured data के लिए एक हल्का **text format** है: objects (`{}`), arrays (`[]`), strings, numbers, booleans और `null`। यह इंसानों के लिए readable है, किसी एक language पर depend नहीं करता, और हर programming language इसे support करती है। इसलिए web APIs, cloud services और AI model requests/responses का यही standard format है।

</details>

---

### 2. `json.load`, `json.loads`, `json.dump` और `json.dumps` में क्या difference है? 🟢

<details>
<summary>👀 Answer देखें</summary>

| Function | कहाँ से | कहाँ तक |
|---|---|---|
| `json.loads(text)` | JSON **string** | Python object |
| `json.load(file)` | JSON **file** | Python object |
| `json.dumps(obj)` | Python object | JSON **string** |
| `json.dump(obj, file)` | Python object | JSON **file** |

`s` का मतलब है **string**।

</details>

---

### 3. Python types JSON में कैसे map होते हैं? 🟢

<details>
<summary>👀 Answer देखें</summary>

`dict` ↔ object, `list`/`tuple` ↔ array, `str` ↔ string, `int`/`float` ↔ number, `True`/`False` ↔ `true`/`false`, `None` ↔ `null`। Tuple array बन जाता है, इसलिए वापस **list** बनकर आता है।

</details>

---

### 4. क्या print किया गया Python dict valid JSON है? 🟡

<details>
<summary>👀 Answer देखें</summary>

नहीं। `print({"a": True})` से `{'a': True}` दिखता है। Single quotes और `True` valid JSON नहीं हैं। Real JSON बनाने के लिए `json.dumps()` use करें: `{"a": true}`।

</details>

---

### 5. कौन से Python types सीधे JSON में convert नहीं हो सकते? 🟡

<details>
<summary>👀 Answer देखें</summary>

Sets, `datetime` objects, custom class objects, bytes, और भी कई। इन पर `TypeError: Object of type ... is not JSON serializable` आता है। पहले इन्हें convert करें (`list(my_set)`, `dt.isoformat()`), या `json.dumps` में `default=str` pass करें, ताकि unknown types strings बन जाएँ।

</details>

---

### 6. JSON में integer dictionary keys का क्या होता है? 🔴

<details>
<summary>👀 Answer देखें</summary>

ये **strings** बन जाती हैं, क्योंकि JSON object keys का string होना ज़रूरी है। `json.loads(json.dumps({1: "a"}))` से `{'1': 'a'}` मिलता है।

</details>

---

### 7. `json.dumps` में `indent` और `ensure_ascii` क्या करते हैं? 🟢

<details>
<summary>👀 Answer देखें</summary>

- `indent=2` line breaks और indentation के साथ pretty-print करता है (इंसानों के लिए easy; size थोड़ा बड़ा)
- `ensure_ascii=False` non-English characters (Hindi, emoji) को `\uXXXX` में escape करने की जगह readable रखता है

</details>

---

### 8. ऐसी nested value safely कैसे पढ़ें जो missing हो सकती है? 🟡

<details>
<summary>👀 Answer देखें</summary>

Empty-dict defaults के साथ `get()` को chain करें:
```python
tokens = response.get("usage", {}).get("totalTokens", 0)
```
Lists के लिए पहले length check करें (या Lesson 12 में `try`/`except` से `IndexError` handle करें)।

</details>

---

### 9. JSON Lines (`.jsonl`) क्या है? यह कब useful है? 🟡

<details>
<summary>👀 Answer देखें</summary>

ऐसी file जिसमें **हर line में एक पूरा JSON object** होता है। File दोबारा लिखे बिना records **append** कर सकते हैं, और बहुत बड़ी files को line by line पढ़ सकते हैं। यह logs, event streams, chat history और AI training/evaluation datasets के लिए common है।

</details>

---

### 10. YAML क्या है? यह JSON से कैसे अलग है? 🟢

<details>
<summary>👀 Answer देखें</summary>

YAML एक human-friendly data format है जो brackets की जगह **indentation** use करता है, **comments** allow करता है, और आम तौर पर quotes की ज़रूरत नहीं होती। यह मुख्य रूप से लोगों द्वारा लिखी जाने वाली **config files** के लिए use होता है (Kubernetes, CI pipelines, Ansible)। JSON मुख्य रूप से programs के बीच **data exchange** के लिए use होता है। Valid JSON (लगभग हमेशा) valid YAML भी होता है।

</details>

---

### 11. `yaml.load` की जगह `yaml.safe_load` क्यों use करें? 🔴

<details>
<summary>👀 Answer देखें</summary>

Unsafe loader वाला `yaml.load` कोई भी Python object बना सकता है, यानी कोई malicious YAML file आपके program से **code run** करवा सकती है। `safe_load` सिर्फ़ basic types बनाता है (dicts, lists, strings, numbers, booleans, `None`)। जो files आपने नहीं लिखीं, उनके लिए हमेशा `safe_load` use करें।

</details>

---

### 12. कई documents वाली YAML file कैसे पढ़ें? 🟢

<details>
<summary>👀 Answer देखें</summary>

Documents `---` से अलग होते हैं। `yaml.safe_load_all(f)` use करें, जो हर document एक-एक करके देता है:
```python
docs = list(yaml.safe_load_all(f))
```

</details>

---

### 13. YAML में "the Norway problem" क्या है? 🔴

<details>
<summary>👀 Answer देखें</summary>

YAML 1.1 में (जिसे PyYAML follow करता है), बिना quotes वाले `yes`, `no`, `on`, `off` booleans बन जाते हैं। इसलिए country code `NO` (Norway) `False` बन जाता है। इसी तरह `1.10` float `1.1` बन जाता है। Fix: जो values text ही रहनी चाहिए, उन पर **quotes** लगाएँ: `country: "NO"`, `version: "1.10"`।

</details>

---

### 14. क्या YAML files में indentation के लिए tabs use हो सकते हैं? 🟢

<details>
<summary>👀 Answer देखें</summary>

नहीं, सिर्फ़ **spaces**। Tab पर `yaml.scanner.ScannerError: ... found character '\t' that cannot start any token` आता है।

</details>

---

### 15. AI model से "structured output" क्या है? 🟡

<details>
<summary>👀 Answer देखें</summary>

Model से fixed format में reply माँगना, आम तौर पर specific keys वाला JSON, ताकि आपका code answer को सीधे use कर सके। Reply फिर भी **text** होता है, इसलिए उसे `json.loads()` से parse करते हैं और use करने से पहले keys validate करते हैं, क्योंकि models कभी-कभी extra text या invalid JSON भी return कर सकते हैं।

</details>

---

## 🌍 Real-world scenario questions

### 16. AWS response में tags `[{"Key": "Name", "Value": "web-1"}, ...]` की तरह आते हैं। Name tag कैसे निकालेंगे? 🟡

<details>
<summary>👀 Answer देखें</summary>

Dict comprehension से list को dict में बदलें, फिर safe default के लिए `get()` use करें:
```python
tags = {t["Key"]: t["Value"] for t in instance.get("Tags", [])}
name = tags.get("Name", "<no name>")
```

</details>

### 17. Amazon Bedrock Converse response से answer text कैसे निकालेंगे? 🟡

<details>
<summary>👀 Answer देखें</summary>

```python
text = response["output"]["message"]["content"][0]["text"]
```
इसे left से right पढ़ें: output → message → content list → पहला block → text।

</details>

### 18. AI extra sentences के साथ markdown code block में wrapped JSON return करता है। इसे parse कैसे करेंगे? 🔴

<details>
<summary>👀 Answer देखें</summary>

JSON वाला part निकालें, जैसे पहले `{` से last `}` तक, फिर उसे parse और validate करें:
```python
start, end = text.find("{"), text.rfind("}")
data = json.loads(text[start:end + 1])
```
फिर उस पर trust करने से पहले check करें कि required keys मौजूद हैं (जैसे set difference से)। (Lesson 12 में आप `json.JSONDecodeError` catch करेंगे, अगर AI invalid JSON return करे।)

</details>

### 19. किसी repo की सारी Kubernetes manifests में missing resource limits कैसे check करेंगे? 🟡

<details>
<summary>👀 Answer देखें</summary>

1. Files ढूँढें: `Path("k8s").rglob("*.yaml")`
2. हर document load करें: `yaml.safe_load_all(f)`
3. हर `Deployment` के लिए `spec.template.spec.containers` पर loop चलाएँ
4. जिन containers में `resources.limits` missing है, उन्हें report करें

इसे CI में run करें, ताकि हर pull request पर यह check हो।

</details>

### 20. आपकी config में `version: 1.10` है, लेकिन app `1.1` पढ़ता है। क्यों, और fix कैसे करेंगे? 🟡

<details>
<summary>👀 Answer देखें</summary>

YAML ने `1.10` को **float** की तरह parse किया, और floats trailing zeros हटा देते हैं। इसे quote करें ताकि यह text ही रहे: `version: "1.10"`।

</details>
