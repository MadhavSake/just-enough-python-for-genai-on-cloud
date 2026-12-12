# Lesson 01 — Windows पर Python Install करें और पहला Program लिखें

🌐 [English](README.md) | **हिंदी**

🎯 **Interview prep:** इस lesson के [Interview questions और answers](interview-questions.hi.md)

कोई coding experience नहीं चाहिए। यह lesson बिल्कुल zero से start होता है।

## इस lesson में आप सीखेंगे
- Program क्या होता है
- Windows पर Python और code editor कैसे install करें
- अपनी पहली Python file कैसे लिखें और run करें
- `print()`, comments, variables, f-strings और `type()`

## Program क्या होता है?
Program computer के लिए instructions की एक list है, जो ऐसी language में लिखी जाती है जिसे computer समझता है।
Python ऐसी ही एक language है। यह लगभग English जैसी पढ़ी जाती है, इसलिए first language के लिए best है।
Python आपकी file को **top से bottom तक, एक-एक line** करके run करता है।

---

## Step 1 — Python install करें
1. **https://www.python.org/downloads/** पर जाएँ और **Download Python 3.x** पर click करें।
2. Download हुआ installer open करें।
3. ⚠️ पहली screen पर **"Add python.exe to PATH"** को tick करें (यह बहुत important है)।
4. **Install Now** पर click करें और install complete होने तक wait करें।

**Alternative (एक command से):** **PowerShell** open करें और run करें:
```powershell
winget install Python.Python.3.13
```

## Step 2 — Installation check करें
PowerShell को close करके फिर से open करें (Start menu → `PowerShell` type करें → open), फिर run करें:
```powershell
python --version
```
आपको `Python 3.13.x` जैसा output दिखना चाहिए।

> अगर *"Python was not found"* आए या Microsoft Store open हो जाए, तो `py --version` try करें।
> अगर वह काम करे, तो इस series की हर command में `python` की जगह `py` use करें।

## Step 3 — Code editor install करें (VS Code)
1. **https://code.visualstudio.com/** से **Visual Studio Code** download करके install करें।
2. VS Code open करें → left side में **Extensions** icon पर click करें → **Python** search करें → **Microsoft** वाला extension install करें।

## Step 4 — Git install करें और code download करें
1. **https://git-scm.com/download/win** से **Git for Windows** download करके install करें (default options ठीक हैं)।
2. PowerShell में run करें:
   ```powershell
   cd $HOME\Documents
   git clone https://github.com/MadhavSake/just-enough-python-for-genai-on-cloud.git
   cd just-enough-python-for-genai-on-cloud
   code .
   ```
   Last command folder को VS Code में open कर देती है।

## Step 5 — अपना पहला program run करें
VS Code में `lesson-01-install-python\hello.py` open करें, फिर terminal open करें (**View → Terminal**) और run करें:
```powershell
python lesson-01-install-python\hello.py
```

## Expected output
```
Hello, World!
Hello, Alex
Alex is 25 years old
<class 'str'>
<class 'int'>
```

---

## Code को line by line समझें

```python
# Lines that start with # are "comments".
```
`#` से start होने वाली line **comment** है। Python इसे ignore करता है, यह सिर्फ़ humans के लिए note है।

```python
print("Hello, World!")
```
`print()` screen पर output दिखाता है। Text हमेशा quotes के अंदर लिखा जाता है: `"like this"` या `'like this'`।

```python
name = "Alex"
age = 25
```
**Variable** एक named box जैसा है जिसमें value store होती है। `=` का मतलब है: right side की value को left side वाले box में store करो।

```python
print("Hello,", name)
```
`print()` में comma लगाकर एक से ज़्यादा values print कर सकते हैं। Python बीच में automatically space डाल देता है।

```python
print(f"{name} is {age} years old")
```
**f-string**: quotes से पहले `f` लगाएँ और variable को `{ }` में लिखें। Python उसकी value text में डाल देता है।

```python
print(type(name))   # <class 'str'>
print(type(age))    # <class 'int'>
```
`type()` बताता है कि variable में किस type की value है। `str` = text (string), `int` = whole number (integer)।

---

## ⚠️ Common mistakes

ये errors आपको अक्सर दिखेंगे। घबराएँ नहीं, error की **last line** पढ़ें, वह बताती है कि गलती क्या है।

### 1. Closing bracket missing
```python
❌ print("Hello"
```
```
SyntaxError: '(' was never closed
```
```python
✅ print("Hello")
```
हर `(` के साथ एक `)` होना चाहिए।

### 2. `print` में capital letter
```python
❌ Print("Hi")
```
```
NameError: name 'Print' is not defined. Did you mean: 'print'?
```
```python
✅ print("Hi")
```
Python case-sensitive है। `print` हमेशा lowercase में लिखा जाता है।

### 3. Text के around quotes भूल जाना
```python
❌ print(Hello)
```
```
NameError: name 'Hello' is not defined
```
```python
✅ print("Hello")
```
Quotes के बिना Python `Hello` को variable name समझता है।

### 4. Line की शुरुआत में extra space
```python
❌     print("Hi")
```
```
IndentationError: unexpected indent
```
```python
✅ print("Hi")
```
Python में line की शुरुआत के spaces का मतलब होता है। अभी के लिए हर line left edge से start करें।

### 5. Text के अंदर same quote
```python
❌ print("It"s ok")
```
```
SyntaxError: unterminated string literal (detected at line 1)
```
```python
✅ print("It's ok")
```
Text के अंदर single quote हो तो बाहर double quotes use करें (या उल्टा)।

---

## Key ideas

| Concept | Example | Meaning |
|---|---|---|
| Comment | `# note` | Python ignore करता है, humans के लिए note |
| print | `print("Hi")` | Screen पर output दिखाता है |
| String | `"Alex"` | Text, हमेशा quotes में |
| Integer | `25` | Whole number, बिना quotes |
| Variable | `age = 25` | Named box जिसमें value store होती है |
| f-string | `f"Age: {age}"` | Text के अंदर variable की value डालता है |
| type | `type(age)` | Value का type बताता है |

---

## 🏋️ Exercises

हर file `lesson-01-install-python` folder के अंदर बनाएँ और run करें। पहले खुद try करें, फिर solution check करें।

### Exercise 1 — About me 🟢 Easy
`ex1_about_me.py` बनाएँ जिसमें दो variables हों: `name` और `city`। f-string use करके print करें:
```
Alex lives in Paris
```
✅ Solution: [`solutions/ex1_about_me.py`](solutions/ex1_about_me.py)

### Exercise 2 — Profile card 🟢 Easy
`ex2_profile_card.py` बनाएँ जिसमें `name`, `age` और `city` हों। एक छोटा card print करें, फिर हर variable का type:
```
----- Profile -----
Name : Alex
Age  : 25
City : Paris
-------------------
<class 'str'> <class 'int'> <class 'str'>
```
✅ Solution: [`solutions/ex2_profile_card.py`](solutions/ex2_profile_card.py)

### Exercise 3 — Fix the bugs 🟡 Medium
इस code में **3 mistakes** हैं। इसे `ex3_fix_the_bugs.py` में copy करें, run करें, हर error पढ़ें और एक-एक करके fix करें:
```python
Print("Welcome to Python")
name = Alex
print(f"Hello, {name}"
```
Expected output:
```
Welcome to Python
Hello, Alex
```
✅ Solution: [`solutions/ex3_fix_the_bugs.py`](solutions/ex3_fix_the_bugs.py)
