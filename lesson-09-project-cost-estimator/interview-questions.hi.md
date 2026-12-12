# Lesson 09 — Interview Questions और Answers

🌐 [English](interview-questions.md) | **हिंदी** · ⬅️ [Lesson पर वापस](README.hi.md)

Levels: 🟢 Basic · 🟡 Intermediate · 🔴 Tricky

ये questions `input()`, program design, और interviewers के "अपना project explain करो" वाले questions के बारे में हैं।

---

### 1. `input()` किस type की value return करता है? 🟢

<details>
<summary>👀 Answer देखें</summary>

हमेशा **string** (`str`), भले ही user number type करे। Math करने से पहले उसे `int()` या `float()` से convert करें।

</details>

---

### 2. User से safely whole number कैसे पढ़ें? 🟡

<details>
<summary>👀 Answer देखें</summary>

ऐसा loop use करें जो input valid होने तक पूछता रहे:
```python
while True:
    text = input("Count: ").strip()
    if text.isdigit():
        count = int(text)
        break
    print("Please type a whole number.")
```
दूसरा common तरीका है `int(text)` के around `try` / `except ValueError` (Lesson 12)।

</details>

---

### 3. User input पर `.strip().lower()` क्यों use करते हैं? 🟢

<details>
<summary>👀 Answer देखें</summary>

Users extra spaces और mixed case में type करते हैं (`" Yes"`, `"YES"`)। Input clean करने से comparisons reliable हो जाते हैं: `" Yes".strip().lower() == "yes"`।

</details>

---

### 4. `while True:` का क्या मतलब है? क्या यह खतरनाक नहीं है? 🟡

<details>
<summary>👀 Answer देखें</summary>

यह ऐसा loop है जो `break` (या `return`) से रुकने तक चलता रहता है। Menus और "पूछते रहो" loops के लिए यह safe और common है, **बशर्ते** बाहर निकलने का साफ़ रास्ता हमेशा हो। उसके बिना यह infinite loop है।

</details>

---

### 5. `if __name__ == "__main__":` क्या करता है? 🟡

<details>
<summary>👀 Answer देखें</summary>

`__name__` की value `"__main__"` सिर्फ़ तब होती है जब file **सीधे run** की जाए। File **import** होने पर `__name__` module का name होता है। यह guard `main()` को सिर्फ़ file run करने पर चलाता है, ताकि दूसरी files program start किए बिना इसके functions import और reuse कर सकें।

</details>

---

### 6. Program को top level की जगह `main()` function में क्यों रखते हैं? 🟡

<details>
<summary>👀 Answer देखें</summary>

- Variables **local** रहते हैं, global नहीं
- Program का starting point साफ़ दिखता है
- `__name__` guard के साथ काम करता है, इसलिए file को safely import कर सकते हैं
- Program को test करना easy हो जाता है

</details>

---

### 7. `assert` क्या करता है? 🟢

<details>
<summary>👀 Answer देखें</summary>

अगर condition `True` है तो `assert condition` कुछ नहीं करता, और `False` है तो program को `AssertionError` के साथ रोक देता है। यह check करने का quick तरीका है कि आपका code expected तरीके से काम कर रहा है:
```python
assert round(monthly_cost(0.1, 730), 2) == 73.0
```

</details>

---

### 8. क्या user input validate करने के लिए `assert` use करना चाहिए? 🔴

<details>
<summary>👀 Answer देखें</summary>

नहीं। `assert` statements **turn off** किए जा सकते हैं (Python को `-O` के साथ run करने पर ये skip हो जाते हैं), और ये user की मदद करने की जगह program crash कर देते हैं। Input validation के लिए `if` checks (या `try` / `except`) use करें; `assert` अपने code की assumptions check करने और tests में use करें।

</details>

---

### 9. Calculations को input और output से अलग क्यों रखें? 🟡

<details>
<summary>👀 Answer देखें</summary>

Pure calculation functions (न `input()`, न `print()`) को sample data से **automatically test** कर सकते हैं, दूसरे programs (web app, report, AI tool) में **reuse** कर सकते हैं, और इन पर **trust** कर सकते हैं, क्योंकि इनका result सिर्फ़ इनके arguments पर depend करता है।

</details>

---

### 10. Prices को `if`/`elif` की जगह dictionary में क्यों store करें? 🟡

<details>
<summary>👀 Answer देखें</summary>

Dict **data को logic से अलग** रखती है। नया server type add करने का मतलब है data की एक line add करना, कई जगह code edit करना नहीं। इससे सारे options पर loop चलाना (menu दिखाने के लिए) और बाद में prices को file या API से load करना भी easy हो जाता है।

</details>

---

### 11. `HOURS_PER_MONTH = 730` जैसे constants क्यों use करें? 🟢

<details>
<summary>👀 Answer देखें</summary>

- Name number का मतलब बताता है (कोई "magic numbers" नहीं)
- अगर value बदले तो **एक** line update करनी पड़ती है
- `UPPER_CASE` signal देता है कि program चलते समय यह change नहीं होना चाहिए

</details>

---

### 12. क्या पैसों के लिए `float` अच्छा है? 🔴

<details>
<summary>👀 Answer देखें</summary>

Floats में छोटी rounding errors हो सकती हैं (`0.1 + 0.2` का result `0.30000000000000004` है)। Estimates और display (`:.2f` के साथ) के लिए floats ठीक हैं। Real billing या accounting के लिए `decimal` module (`Decimal("0.10")`) use करें, या amounts को cents में integers की तरह store करें।

</details>

---

### 13. CLI क्या है? 🟢

<details>
<summary>👀 Answer देखें</summary>

**Command-Line Interface**: ऐसा program जिसे buttons click करने की जगह terminal में type करके use करते हैं। `git`, `aws`, `gcloud` और `kubectl` जैसे tools CLIs हैं।

</details>

---

### 14. यह program पूछने की जगह `--budget 300` जैसे options कैसे accept करेगा? 🔴

<details>
<summary>👀 Answer देखें</summary>

Command-line arguments पढ़ने के लिए standard library का `argparse` module use करें:
```python
import argparse
parser = argparse.ArgumentParser()
parser.add_argument("--budget", type=int, required=True)
args = parser.parse_args()
print(args.budget)
```
`aws` और `kubectl` जैसे tools अपने options ऐसे ही पढ़ते हैं। (आप इसे Project #2 में use करेंगे।)

</details>

---

### 15. DRY क्या है? यह project इसे कहाँ follow करता है? 🟢

<details>
<summary>👀 Answer देखें</summary>

**Don't Repeat Yourself।** Project "पूछते रहो" logic को एक बार `ask_int()` / `ask_choice()` में लिखता है और हर question के लिए reuse करता है, और cost formula को एक बार `item_monthly_cost()` में।

</details>

---

## 🌍 Real-world scenario questions

### 16. "अपना बनाया कोई project explain करो।" इस project को कैसे describe करेंगे? 🟡

<details>
<summary>👀 Answer देखें</summary>

अच्छा structure: **problem → design → result → next steps**।
> "मैंने एक CLI बनाया जो monthly cloud costs estimate करता है। Price catalog एक dict है, इसलिए नया server type add करना data की एक line है। Input reusable helper functions से validate होता है, इसलिए गलत input पर program कभी crash नहीं होता। Calculations pure functions हैं जिन्हें `assert` से check किया गया है, और ये input/output code से अलग हैं। Report totals, सबसे बड़ा cost driver और budget alert दिखाती है। आगे मैं cloud provider के pricing API से real prices load करूँगा और `argparse` से command-line arguments add करूँगा।"

</details>

### 17. User server count के लिए `abc` type करता है और script crash हो जाती है। Fix कैसे करेंगे? 🟢

<details>
<summary>👀 Answer देखें</summary>

Convert करने से पहले validate करें: question को "पूछते रहो" loop में रखें जो `text.isdigit()` check करे (या `try` / `except` से `ValueError` catch करें)।

</details>

### 18. Prices हर महीने बदलती हैं। हर बार code edit करने से कैसे बचेंगे? 🟡

<details>
<summary>👀 Answer देखें</summary>

Catalog को code से बाहर एक **config file** (JSON या YAML, Lesson 11) में ले जाएँ, या provider के **pricing API** (Lesson 14) से prices fetch करें। फिर code startup पर data पढ़ता है और खुद unchanged रहता है।

</details>

### 19. AI इस tool को और useful कैसे बना सकता है? 🟡

<details>
<summary>👀 Answer देखें</summary>

Cart summary को AI model को cost-saving tips माँगने वाले prompt के साथ भेजें (Exercise 5), जैसे "dev servers को छोटे types पर switch करो" या "steady production load के लिए reserved/committed-use pricing use करो"। Program messages बनाता है, और AI suggestions return करता है जो user को दिखाए जाते हैं।

</details>
