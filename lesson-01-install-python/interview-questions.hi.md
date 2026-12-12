# Lesson 01 — Interview Questions और Answers

🌐 [English](interview-questions.md) | **हिंदी** · ⬅️ [Lesson पर वापस](README.hi.md)

Levels: 🟢 Basic · 🟡 Intermediate · 🔴 Tricky

---

### 1. Python क्या है? 🟢

<details>
<summary>👀 Answer देखें</summary>

Python एक **high-level, general-purpose programming language** है, जो अपने simple और readable syntax के लिए जानी जाती है। इसका use automation, web apps, data analysis, cloud scripting और AI/ML में होता है।

</details>

---

### 2. AI और cloud के काम में Python इतनी popular क्यों है? 🟢

<details>
<summary>👀 Answer देखें</summary>

- पढ़ने और लिखने में easy है, इसलिए चीज़ें fast बनती हैं
- Libraries का बहुत बड़ा ecosystem: AI (`pandas`, `numpy`, PyTorch), cloud (AWS के लिए `boto3`, Google Cloud SDK), web (`FastAPI`)
- Amazon Bedrock और Google Vertex AI जैसी AI services official Python SDKs देती हैं
- Community बड़ी है, इसलिए ज़्यादातर problems के answers online पहले से मिल जाते हैं

</details>

---

### 3. Python compiled है या interpreted? 🟡

<details>
<summary>👀 Answer देखें</summary>

आम तौर पर इसे **interpreted** कहते हैं: आप `.py` file को सीधे run करते हैं, अलग से build step नहीं होता।
Background में Python पहले code को **bytecode** में convert करता है (`__pycache__` में `.pyc` files), और Python Virtual Machine उस bytecode को line by line run करती है।

</details>

---

### 4. Python file को कैसे run करता है? 🟢

<details>
<summary>👀 Answer देखें</summary>

**Top से bottom तक, एक-एक line।** अगर किसी line में error है तो Python वहीं रुक जाता है, और उसके नीचे की lines run नहीं होतीं।

</details>

---

### 5. `.py` file क्या है? 🟢

<details>
<summary>👀 Answer देखें</summary>

Python code वाली एक plain text file। इसे ऐसे run करते हैं:
```powershell
python hello.py
```

</details>

---

### 6. `print()` क्या करता है? 🟢

<details>
<summary>👀 Answer देखें</summary>

यह screen पर output दिखाता है। Comma से अलग करके कई values print कर सकते हैं, और यह उनके बीच space डाल देता है:
```python
print("Hello,", "Alex")   # Hello, Alex
```

</details>

---

### 7. Python में comments कैसे लिखते हैं? 🟢

<details>
<summary>👀 Answer देखें</summary>

`#` से। उस line में `#` के बाद का सब कुछ Python ignore करता है:
```python
# This is a comment
print("Hi")   # this is also a comment
```
Python में multi-line comment का कोई special syntax नहीं है, हर line पर `#` लगाएँ। Triple quotes (`"""..."""`) वाली strings को **docstrings** की तरह functions document करने के लिए use करते हैं (ये आप आगे देखेंगे)।

</details>

---

### 8. Single quotes या double quotes, कौन सा correct है? 🟢

<details>
<summary>👀 Answer देखें</summary>

दोनों काम करते हैं और मतलब same है: `'Alex'` और `"Alex"`।
जिस text में एक type का quote हो, उसे दूसरे type से wrap करें: `"It's working"`।

</details>

---

### 9. PATH क्या है, और Windows पर "Add python.exe to PATH" tick क्यों करते हैं? 🟡

<details>
<summary>👀 Answer देखें</summary>

PATH folders की एक list है, जहाँ Windows command type करने पर programs ढूँढता है।
अगर Python का folder PATH में नहीं है, तो PowerShell में `python` type करने पर *"not recognized"* आता है या Microsoft Store open हो जाता है।

</details>

---

### 10. Windows पर `python` और `py` में क्या difference है? 🟡

<details>
<summary>👀 Answer देखें</summary>

- `python` वह Python run करता है जो PATH में मिलता है
- `py` **Python Launcher for Windows** है। यह PATH set न हो तब भी काम करता है, और version choose कर सकता है: `py -3.13 hello.py`

</details>

---

### 11. Syntax error और runtime error में क्या difference है? 🟡

<details>
<summary>👀 Answer देखें</summary>

- **Syntax error:** code Python की grammar तोड़ता है, इसलिए **कुछ भी run नहीं होता**। Example: `print("Hi"` (`)` missing)
- **Runtime error (exception):** code valid है, लेकिन run होते समय fail होता है। Example: `name` बनाया ही नहीं और `print(name)` किया → `NameError`

</details>

---

### 12. Python 2 vs Python 3? 🟢

<details>
<summary>👀 Answer देखें</summary>

Python 2 का **2020** में end of life हो गया, अब उसे updates नहीं मिलते। हमेशा **Python 3** use करें।
एक दिखने वाला difference: Python 2 में `print "Hi"` चलता था, Python 3 में `print` एक function है: `print("Hi")`।

</details>

---

### 13. IDE या code editor क्या है? VS Code क्यों use करें? 🟢

<details>
<summary>👀 Answer देखें</summary>

Code लिखने का tool। Python extension के साथ VS Code में syntax colours, auto-complete, error highlighting, built-in terminal और debugging मिलते हैं, जिससे सीखना और गलतियाँ ढूँढना easy हो जाता है।

</details>

---

## 🌍 Real-world scenario questions

### 14. आपके teammate के Windows laptop पर "`python` is not recognized" आ रहा है। आप क्या check करेंगे? 🟡

<details>
<summary>👀 Answer देखें</summary>

1. Python installed है? `py --version` try करें।
2. "Add python.exe to PATH" tick किया था? नहीं किया, तो installer फिर से run करें → **Modify** → "Add Python to environment variables" enable करें।
3. Install के बाद PowerShell फिर से open किया? पुरानी window PATH के changes नहीं देखती।

</details>

### 15. Cloud application में `print()` का output कहाँ जाता है? 🟡

<details>
<summary>👀 Answer देखें</summary>

Cloud services में `print()` का output आम तौर पर app के **logs** बन जाता है। जैसे AWS Lambda इसे **CloudWatch Logs** में भेजता है, और Google Cloud Run इसे **Cloud Logging** में। इसलिए cloud में `print()` अक्सर पहला debugging tool होता है। (बड़े apps `logging` module use करते हैं, जो आगे cover होगा।)

</details>
