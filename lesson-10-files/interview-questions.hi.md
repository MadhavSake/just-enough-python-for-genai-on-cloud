# Lesson 10 — Interview Questions और Answers

🌐 [English](interview-questions.md) | **हिंदी** · ⬅️ [Lesson पर वापस](README.hi.md)

Levels: 🟢 Basic · 🟡 Intermediate · 🔴 Tricky

---

### 1. Python में file को open करके कैसे पढ़ते हैं? 🟢

<details>
<summary>👀 Answer देखें</summary>

```python
with open("notes.txt", "r", encoding="utf-8") as f:
    text = f.read()
```
`"r"` (read) default mode है, इसलिए `open("notes.txt", encoding="utf-8")` भी same काम करता है।

</details>

---

### 2. Files के साथ काम करते समय `with` क्यों use करना चाहिए? 🟢

<details>
<summary>👀 Answer देखें</summary>

`with` एक **context manager** है: block end होने पर यह file को अपने आप close कर देता है, अंदर error आए तब भी। Close न हुई files वह data खो सकती हैं जो लिखा गया लेकिन अभी disk पर save नहीं हुआ, और Windows पर file locked रहती है।

</details>

---

### 3. Main file modes कौन से हैं? 🟢

<details>
<summary>👀 Answer देखें</summary>

| Mode | Meaning |
|---|---|
| `"r"` | read (file missing हो तो error) |
| `"w"` | write (file बनाता है, या पहले से मौजूद file को **empty** कर देता है) |
| `"a"` | append (end में add करता है) |
| `"x"` | सिर्फ़ create (file पहले से हो तो error) |
| `"b"` | binary, दूसरे modes के साथ: `"rb"`, `"wb"` (images, PDFs) |
| `"+"` | read और write: `"r+"` |

</details>

---

### 4. `read()`, `readline()` और `readlines()` में क्या difference है? 🟡

<details>
<summary>👀 Answer देखें</summary>

- `read()`: पूरी file एक string की तरह
- `readline()`: **अगली एक line**
- `readlines()`: सारी lines की list (हर line `\n` पर end होती है)

बड़ी files के लिए file object पर loop चलाएँ (`for line in f:`), यह एक बार में एक line पढ़ता है।

</details>

---

### 5. बहुत बड़ी file (जैसे 10 GB) को memory खत्म हुए बिना कैसे पढ़ें? 🟡

<details>
<summary>👀 Answer देखें</summary>

उस पर line by line loop चलाएँ:
```python
with open("huge.log", encoding="utf-8") as f:
    for line in f:
        process(line)
```
एक बार में सिर्फ़ एक line memory में रहती है। `read()` और `readlines()` से बचें, ये सब कुछ load कर लेते हैं।

</details>

---

### 6. File से पढ़ी गई lines `\n` पर end क्यों होती हैं? इसे कैसे हटाएँ? 🟢

<details>
<summary>👀 Answer देखें</summary>

Newline character file के content का हिस्सा है। इसे `line.strip()` से हटाएँ (या सिर्फ़ newline हटाने के लिए `line.rstrip("\n")`)। `text.splitlines()` `\n` के बिना lines देता है।

</details>

---

### 7. `encoding="utf-8"` क्या करता है, और इसे specify क्यों करें? 🟡

<details>
<summary>👀 Answer देखें</summary>

यह Python को बताता है कि disk के bytes को text में कैसे बदलना है। Specify न करें तो Python operating system का default use करता है, जो Windows पर अलग encoding हो सकती है। तब non-English characters (Hindi, emoji, `°`) वाली file `UnicodeDecodeError` के साथ fail हो सकती है या गड़बड़ text दिख सकता है। Portable code के लिए हमेशा `utf-8` specify करें।

</details>

---

### 8. `pathlib` क्या है? यह string paths से बेहतर क्यों है? 🟡

<details>
<summary>👀 Answer देखें</summary>

`pathlib.Path` file paths को objects की तरह represent करता है:
- `/` से जोड़ें: `Path("data") / "app.log"`, यह Windows, Mac और Linux पर काम करता है
- Parts easy हैं: `.name`, `.stem`, `.suffix`, `.parent`
- Useful methods: `.exists()`, `.mkdir()`, `.glob()`, `.read_text()`, `.write_text()`

String paths में separators manually लगाने पड़ते हैं, और Windows पर backslash bugs होने का खतरा रहता है।

</details>

---

### 9. `Path.cwd()` और `Path(__file__).parent` में क्या difference है? 🔴

<details>
<summary>👀 Answer देखें</summary>

- `Path.cwd()`: वह folder जहाँ से program **start किया गया** (आपके terminal की location के साथ बदलता है)
- `Path(__file__).parent`: वह folder **जिसमें script है** (हमेशा same)

आपकी script के साथ आने वाली files ढूँढने के लिए `Path(__file__).parent` use करें, ताकि script कहीं से भी run हो, काम करे।

</details>

---

### 10. File open करने से पहले कैसे check करें कि वह exist करती है? 🟢

<details>
<summary>👀 Answer देखें</summary>

```python
from pathlib import Path
if Path("config.json").exists():
    ...
```
(Lesson 12 में आप `try` / `except` से `FileNotFoundError` handle करना भी सीखेंगे।)

</details>

---

### 11. किसी folder की सारी `.log` files, sub-folders समेत, कैसे list करें? 🟢

<details>
<summary>👀 Answer देखें</summary>

```python
Path("logs").glob("*.log")     # सिर्फ़ यह folder
Path("logs").rglob("*.log")    # यह folder और सारे sub-folders
```

</details>

---

### 12. Nested folders एक step में कैसे बनाएँ? 🟢

<details>
<summary>👀 Answer देखें</summary>

```python
Path("reports/2026/12").mkdir(parents=True, exist_ok=True)
```
`parents=True` missing parent folders बनाता है; `exist_ok=True` folder पहले से हो तो error नहीं आने देता।

</details>

---

### 13. CSV file क्या है? इसे dicts की list में कैसे पढ़ें? 🟢

<details>
<summary>👀 Answer देखें</summary>

Plain-text table: पहली line में column names होते हैं और हर line एक row है, जिसमें values commas से अलग होती हैं।
```python
import csv
with open("servers.csv", newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
```

</details>

---

### 14. CSV पढ़ने के लिए सिर्फ़ `line.split(",")` क्यों नहीं use करते? 🔴

<details>
<summary>👀 Answer देखें</summary>

क्योंकि CSV values में quotes के अंदर commas हो सकते हैं, जैसे `"Mumbai, India",42`। `split(",")` इसे गलत columns में तोड़ देगा। `csv` module quoting, escaping और अलग-अलग line endings को सही तरीके से handle करता है।

</details>

---

### 15. CSV files को `newline=""` के साथ क्यों open करते हैं? 🟡

<details>
<summary>👀 Answer देखें</summary>

`csv` module line endings खुद handle करता है। `newline=""` के बिना Python भी उन्हें translate करता है, और Windows पर writing के समय हर row के बीच एक empty line आ जाती है।

</details>

---

### 16. CSV file से पढ़ी गई values किस type की होती हैं? 🟢

<details>
<summary>👀 Answer देखें</summary>

हमेशा **strings**। Calculations से पहले numbers को `int()` / `float()` से convert करें।

</details>

---

### 17. Dicts की list को CSV file में कैसे लिखेंगे? 🟢

<details>
<summary>👀 Answer देखें</summary>

```python
with open("out.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["name", "cost"])
    writer.writeheader()
    writer.writerows(rows)
```

</details>

---

### 18. Text mode और binary mode में क्या difference है? 🔴

<details>
<summary>👀 Answer देखें</summary>

- **Text mode** (`"r"`, `"w"`): आप `str` read/write करते हैं; encoding और line endings Python handle करता है
- **Binary mode** (`"rb"`, `"wb"`): आप raw `bytes` read/write करते हैं; कुछ भी change नहीं होता

Non-text files के लिए binary mode use करें: images, PDFs, ZIP files, या cloud storage में files upload करते समय।

</details>

---

## 🌍 Real-world scenario questions

### 19. आपकी script अपने folder से run करने पर काम करती है, लेकिन कहीं और से run करने पर `FileNotFoundError` देती है। क्यों? 🟡

<details>
<summary>👀 Answer देखें</summary>

यह `"data/app.log"` जैसा **relative path** use करती है, जो current working folder से resolve होता है। इसकी जगह script की location से path बनाएँ:
```python
DATA = Path(__file__).parent / "data" / "app.log"
```

</details>

### 20. बड़ी log file की सारी ERROR lines को new file में कैसे निकालेंगे? 🟡

<details>
<summary>👀 Answer देखें</summary>

```python
with open("app.log", encoding="utf-8") as src, open("errors.log", "w", encoding="utf-8") as dst:
    for line in src:
        if " ERROR " in line:
            dst.write(line)
```
Line by line है, इसलिए किसी भी size की file पर काम करता है।

</details>

### 21. आपकी chat history file में हमेशा सिर्फ़ last conversation रहती है। क्या गलत है? 🟢

<details>
<summary>👀 Answer देखें</summary>

File `"w"` से open हो रही है, जो उसे हर बार empty कर देता है। End में add करते रहने के लिए `"a"` (append) use करें।

</details>

### 22. RAG system के लिए documents का folder कैसे तैयार करेंगे? 🔴

<details>
<summary>👀 Answer देखें</summary>

1. हर file ढूँढें: `for path in docs.glob("*.txt"):`
2. हर एक को पढ़ें: `path.read_text(encoding="utf-8")`
3. उसे chunks में divide करें (words या sentences से, ideally overlap के साथ)
4. Chunks को metadata (source document, chunk id) के साथ save करें, जैसे CSV या JSON file में, ताकि बाद में उन्हें embeddings में बदलकर search किया जा सके

</details>
