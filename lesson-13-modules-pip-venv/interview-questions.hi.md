# Lesson 13 — Interview Questions और Answers

🌐 [English](interview-questions.md) | **हिंदी** · ⬅️ [Lesson पर वापस](README.hi.md)

Levels: 🟢 Basic · 🟡 Intermediate · 🔴 Tricky

---

### 1. Module, package और library में क्या difference है? 🟢

<details>
<summary>👀 Answer देखें</summary>

- **Module**: एक single `.py` file
- **Package**: modules का folder जिसमें `__init__.py` file हो
- **Library**: packages/modules के collection के लिए informal शब्द, जिसे आप install और reuse करते हैं (जैसे `requests`, `boto3`)

</details>

---

### 2. Import करने के अलग-अलग तरीके कौन से हैं? 🟢

<details>
<summary>👀 Answer देखें</summary>

```python
import math                       # math.ceil() की तरह use करें
from math import ceil             # ceil() की तरह use करें
import statistics as stats        # stats.mean() की तरह use करें
from math import *                # सब कुछ import करता है, इससे बचें
```

</details>

---

### 3. `from module import *` को discourage क्यों करते हैं? 🟡

<details>
<summary>👀 Answer देखें</summary>

यह हर public name को आपकी file में डाल देता है, इसलिए पता नहीं चलता कि कोई name कहाँ से आया, और यह आपके अपने variables या दूसरे imports के names को चुपचाप **overwrite** कर सकता है। Explicit imports ज़्यादा clear और safe हैं।

</details>

---

### 4. `if __name__ == "__main__":` क्या करता है? 🟢

<details>
<summary>👀 Answer देखें</summary>

File **सीधे run** होने पर `__name__` की value `"__main__"` होती है, और **import** होने पर module का name। Guard के नीचे का code सिर्फ़ file run करने पर चलता है, इसलिए module में self-test या CLI हो सकता है जो import पर run नहीं होता।

</details>

---

### 5. `__init__.py` किसलिए है? 🟡

<details>
<summary>👀 Answer देखें</summary>

यह folder को regular package mark करती है और package पहली बार import होने पर run होती है। इसे अक्सर सबसे useful names को top level पर expose करने (`from mytools import monthly_cost`) और `__all__` define करने के लिए use करते हैं।

</details>

---

### 6. Import करने पर Python module कैसे ढूँढता है? 🔴

<details>
<summary>👀 Answer देखें</summary>

यह `sys.path` में listed folders को order में search करता है:
1. run हो रही script का folder
2. `PYTHONPATH` environment variable के folders (अगर set हो)
3. standard library
4. `site-packages`, जहाँ `pip` packages install करता है (venv active हो तो उसके अंदर)

**पहला** match जीतता है। इसीलिए आपकी script के बगल में `random.py` नाम की file असली `random` module को छुपा देती है।

</details>

---

### 7. `pip` क्या है? PyPI क्या है? 🟢

<details>
<summary>👀 Answer देखें</summary>

`pip` Python का package installer है। **PyPI** (pypi.org, Python Package Index) वह public repository है जहाँ से यह packages download करता है।

</details>

---

### 8. सिर्फ़ `pip install` की जगह `python -m pip install` क्यों use करें? 🟡

<details>
<summary>👀 Answer देखें</summary>

`python -m pip` guarantee करता है कि आप **उसी** Python का `pip` use कर रहे हैं। एक machine पर कई Pythons या venvs हों, तो plain `pip` किसी ऐसे Python में install कर सकता है जो वह नहीं है जिसे आप run करते हैं।

</details>

---

### 9. Virtual environment क्या है, और इसे क्यों use करें? 🟢

<details>
<summary>👀 Answer देखें</summary>

एक folder जिसमें उसका अपना Python और अपने installed packages होते हैं, हर project के लिए अलग। यह projects के बीच version conflicts से बचाता है, global Python को clean रखता है, और project को reproducible बनाता है। कोई भी इसे `requirements.txt` से दोबारा बना सकता है।

</details>

---

### 10. Windows पर venv कैसे बनाएँ और activate करें? 🟢

<details>
<summary>👀 Answer देखें</summary>

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1          # PowerShell
.venv\Scripts\activate.bat          # Command Prompt
```
Mac/Linux पर: `source .venv/bin/activate`। बाहर निकलने के लिए `deactivate`।

</details>

---

### 11. क्या `.venv` folder को git में commit करना चाहिए? 🟢

<details>
<summary>👀 Answer देखें</summary>

नहीं। यह बड़ा होता है, इसमें आपके OS और machine के लिए specific files होती हैं, और इसे कभी भी `pip install -r requirements.txt` से दोबारा बनाया जा सकता है। इसे `.gitignore` में add करें।

</details>

---

### 12. `requirements.txt` क्या है? `>=` और `==` में क्या difference है? 🟡

<details>
<summary>👀 Answer देखें</summary>

उन packages की list वाली file जो project को चाहिए, `pip install -r requirements.txt` से install होती है।
- `requests>=2.31`: 2.31 या उससे ऊपर का कोई भी version (flexible, लेकिन time के साथ builds बदल सकते हैं)
- `requests==2.34.2`: exactly वही version (reproducible)

Production apps आम तौर पर exact versions pin करते हैं (अक्सर `pip freeze` से बनाकर, या `pip-tools`, Poetry या uv जैसे tools से जो lock file manage करते हैं)।

</details>

---

### 13. `pip freeze` ऐसा क्या दिखाता है जो शायद `requirements.txt` में न हो? 🟡

<details>
<summary>👀 Answer देखें</summary>

**हर** installed package उसके exact version के साथ, **transitive dependencies** समेत (आपके packages को जो packages चाहिए, जैसे `requests` के लिए `urllib3`)।

</details>

---

### 14. Environment variable क्या है? 🟢

<details>
<summary>👀 Answer देखें</summary>

आपके code के बाहर, operating system या process environment में stored एक named setting। Python में इसे `os.getenv("NAME", default)` या `os.environ["NAME"]` से पढ़ते हैं। Values हमेशा strings होती हैं।

</details>

---

### 15. `os.getenv("X")` और `os.environ["X"]` में क्या difference है? 🟢

<details>
<summary>👀 Answer देखें</summary>

Variable missing हो तो `os.getenv("X")` `None` (या default) return करता है। `os.environ["X"]` `KeyError` raise करता है।

</details>

---

### 16. `bool(os.getenv("DEBUG"))` एक bug क्यों है? 🔴

<details>
<summary>👀 Answer देखें</summary>

Environment variables strings होते हैं, और कोई भी non-empty string truthy होती है, इसलिए `"false"`, `"0"` और `"no"` सब `True` बन जाते हैं। Text compare करें: `value.strip().lower() in ("1", "true", "yes", "on")`।

</details>

---

### 17. `.env` file क्या है? `.env.example` क्या है? 🟢

<details>
<summary>👀 Answer देखें</summary>

- `.env`: `KEY=VALUE` settings और secrets वाली local file, जिसे `python-dotenv` load करता है। इसे `.gitignore` में होना ज़रूरी है।
- `.env.example`: committed template जिसमें same keys होती हैं लेकिन **fake** values, ताकि दूसरों को पता रहे कि कौन सी settings बनानी हैं।

</details>

---

### 18. क्या `load_dotenv()` पहले से set variables को overwrite करता है? 🔴

<details>
<summary>👀 Answer देखें</summary>

नहीं। Default में पहले से मौजूद environment variables **जीतते** हैं (`override=False`)। इससे real environment (server, CI, Kubernetes) local `.env` की values को override कर सकता है। इसे बदलने के लिए `load_dotenv(override=True)` use करें।

</details>

---

### 19. आपके teammate ने गलती से API key GitHub पर push कर दी। आपको क्या करना चाहिए? 🔴

<details>
<summary>👀 Answer देखें</summary>

1. Provider के console में **key को तुरंत revoke/rotate करें**। मानकर चलें कि वह पहले ही चोरी हो चुकी है (bots कुछ minutes में GitHub scan कर लेते हैं)
2. नई key बनाएँ और उसे `.env` / secrets manager में रखें
3. उसे code से हटाएँ, और ज़रूरत हो तो git history से भी। लेकिन असली protection key rotate करने से ही मिलती है
4. Misuse के लिए usage logs और billing check करें

</details>

---

## 🌍 Real-world scenario questions

### 20. `import boto3` `ModuleNotFoundError` देता है, लेकिन आपको पक्का पता है कि आपने इसे install किया था। आप क्या check करेंगे? 🟡

<details>
<summary>👀 Answer देखें</summary>

1. क्या venv **activated** है? (Prompt में `(.venv)` दिख रहा है?)
2. `python -c "import sys; print(sys.executable)"` run करें। क्या यह venv का Python है?
3. **उसी** Python से `python -m pip show boto3` run करें
4. VS Code में selected interpreter check करें

लगभग हमेशा package किसी ऐसे Python में install हुआ होता है जो code run करने वाले Python से अलग है।

</details>

### 21. Containerised Python app को अपना database password कैसे मिलना चाहिए? 🟡

<details>
<summary>👀 Answer देखें</summary>

Runtime पर inject किए गए **environment variable** (या mounted secret file) से। Kubernetes में pod के `env` में referenced `Secret` के through, AWS पर Secrets Manager या Parameter Store से। इसे कभी image या code में न डालें।

</details>

### 22. आपकी app locally काम करती है लेकिन CI में अलग library version की वजह से fail होती है। इसे कैसे रोकेंगे? 🟡

<details>
<summary>👀 Answer देखें</summary>

`requirements.txt` में exact versions (`==`) pin करें (या lock file use करें), CI में fresh venv बनाएँ, और उसी file से install करें। तब local और CI दोनों same versions use करेंगे।

</details>

### 23. छोटी GenAI app के code को कैसे structure करेंगे? 🟡

<details>
<summary>👀 Answer देखें</summary>

Focused modules वाले package की तरह, जैसे:
```
app/
├── __init__.py
├── config.py     # env / .env से settings load करना
├── prompts.py    # prompt templates
├── llm.py        # AI model call करने वाला function (retries के साथ)
└── main.py       # if __name__ == "__main__": वाला entry point
requirements.txt
.env.example
```

</details>
