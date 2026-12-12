# Lesson 13 — Modules, `pip` और Virtual Environments

🌐 [English](README.md) | **हिंदी**

🎯 **Interview prep:** इस lesson के [Interview questions और answers](interview-questions.hi.md)

अब तक आपने सिर्फ़ वही use किया है जो Python के **साथ** आता है। लेकिन real cloud और AI काम के लिए दूसरों की बनाई libraries चाहिए: AWS के लिए **boto3**, Google Cloud libraries, AI SDKs, web APIs के लिए `requests`। इस lesson में आप सीखेंगे:
- code **import** करना: Python की standard library से, अपनी files से, और अपने packages से
- `pip` से libraries **install** करना
- हर project की libraries को **virtual environment** (`venv`) से अलग रखना
- settings और **secrets** (API keys) को environment variables और `.env` files से code से बाहर रखना

इस lesson के बाद का सब कुछ (boto3, Bedrock, Vertex AI, FastAPI) इसी पर depend करता है।

| # | Topic | File |
|---|---|---|
| 1 | Modules import करना | [`01_importing_modules.py`](01_importing_modules.py) |
| 2 | आपका अपना module | [`02_your_own_module.py`](02_your_own_module.py) + [`cloud_utils.py`](cloud_utils.py) |
| 3 | Packages (modules का folder) | [`03_using_a_package.py`](03_using_a_package.py) + [`mytools/`](mytools/) |
| 4 | `pip`, `venv` और `requirements.txt` | [`04_check_environment.py`](04_check_environment.py) + [`requirements.txt`](requirements.txt) |
| 5 | Environment variables और `.env` | [`05_env_variables.py`](05_env_variables.py) + [`.env.example`](.env.example) |
| 6 | Real-world example | [`06_real_world_example.py`](06_real_world_example.py) |

```powershell
python lesson-13-modules-pip-venv\01_importing_modules.py
```

---

## 1. Modules import करना

▶️ Code: [`01_importing_modules.py`](01_importing_modules.py) · Run: `python lesson-13-modules-pip-venv\01_importing_modules.py`

**Module** ready-made code से भरी एक Python file है। Python के साथ ऐसे सैकड़ों modules आते हैं, जिन्हें **standard library** कहते हैं। आप `json`, `csv`, `time` और `pathlib` पहले ही use कर चुके हैं।

Import करने के तीन तरीके:

| Style | Code | फिर ऐसे use करें |
|---|---|---|
| पूरा module | `import math` | `math.ceil(7 / 3)` |
| सिर्फ़ कुछ names | `from datetime import date, timedelta` | `date(2026, 12, 12)` |
| Nickname के साथ | `import statistics as stats` | `stats.mean(values)` |

Standard library के useful modules:

| Module | किसके लिए | Example |
|---|---|---|
| `math` | maths | `math.ceil(7 / 3)` → `3` (**ऊपर** की तरफ round) |
| `datetime` | dates और times | `date.today()`, `timedelta(days=30)` |
| `statistics` | averages | `stats.mean(...)`, `stats.median(...)` |
| `random` | random choices | `random.choice(regions)` |
| `os` | operating system, environment variables | `os.getenv("APP_ENV")` |
| `sys` | चल रहा Python | `sys.executable`, `sys.version` |
| `json`, `csv`, `pathlib`, `time` | Lessons 10–12 | — |

💡 सारी `import` lines file के **top** पर रखें, इससे एक नज़र में दिख जाता है कि file किन चीज़ों पर depend करती है।

💡 किसी भी module को explore करें: `dir(math)` उसके names list करता है, `help(math.ceil)` documentation दिखाता है।

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** cluster का size तय करने के लिए `math.ceil(requests_per_second / capacity_per_server)`; जल्दी expire होने वाले certificates ढूँढने के लिए `datetime`
- **GenAI:** आपकी AI app कितनी fast respond करती है, यह measure करने के लिए `statistics.mean(latencies)`

---

## 2. आपका अपना module

▶️ Code: [`02_your_own_module.py`](02_your_own_module.py) · Run: `python lesson-13-modules-pip-venv\02_your_own_module.py`

**हर `.py` file एक module है।** [`cloud_utils.py`](cloud_utils.py) में functions और constants हैं। **Same folder** की कोई भी file इन्हें import कर सकती है:

```python
import cloud_utils
cloud_utils.monthly_cost(0.096, 2)

from cloud_utils import monthly_cost, VALID_ENVS
```

अब Lesson 09 वाला `if __name__ == "__main__":` guard पूरी तरह समझ आता है:

| आप... | `cloud_utils.py` के अंदर `__name__` | Guarded block |
|---|---|---|
| `python cloud_utils.py` run करते हैं | `"__main__"` | ✅ run होता है (self-test) |
| दूसरी file से `import cloud_utils` करते हैं | `"cloud_utils"` | ❌ run नहीं होता |

इसलिए module में एक quick self-test हो सकता है, जो दूसरे इसे import करें तब कभी run नहीं होता।

⚠️ Module names valid Python names होने चाहिए: `cloud_utils.py` ✅ — `02_helpers.py` ❌ (number से start नहीं हो सकता) — `cloud-utils.py` ❌ (`-` नहीं चलेगा)। इसीलिए lesson files (`01_...`) import नहीं हो सकतीं, लेकिन `cloud_utils.py` हो सकती है।

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** आपके common functions (tagging, naming, cost) वाली एक `aws_helpers.py`, जिसे आपकी सारी scripts import करती हैं। Bug एक बार fix करो, हर script को fix मिल जाता है
- **GenAI:** `prompts.py` में आपके सारे prompt templates; `ai_client.py` में model call करने वाला function

---

## 3. Packages (modules का folder)

▶️ Code: [`03_using_a_package.py`](03_using_a_package.py) · Run: `python lesson-13-modules-pip-venv\03_using_a_package.py`

जब बहुत सारे modules हों, तो उन्हें एक **package** में group करें: एक **folder** जिसके अंदर `__init__.py` file हो।

```
mytools/
├── __init__.py      # folder को package बनाती है
├── costs.py         # monthly_cost(), yearly_cost()
└── text.py          # clean_name(), mask_secret()
```

```python
from mytools.costs import HOURS_PER_MONTH          # package के अंदर के module से
from mytools import monthly_cost, mask_secret      # package से (__init__.py के through)
import mytools as mt                               # पूरा package
```

Package import होने पर `__init__.py` run होती है। यहाँ यह सबसे useful functions import करती है, ताकि users `from mytools.costs import monthly_cost` की जगह `from mytools import monthly_cost` लिख सकें।

💡 `pip` से install होने वाली हर library, जैसे `requests`, `boto3`, `yaml`, ऐसा ही एक package है, बस बड़ा।

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** team का internal toolkit: `platform_tools/aws.py`, `platform_tools/k8s.py`, `platform_tools/alerts.py`
- **GenAI:** AI app को `app/prompts.py`, `app/llm.py`, `app/rag.py`, `app/api.py` में divide करना

---

## 4. `pip`, `venv` और `requirements.txt`

▶️ Code: [`04_check_environment.py`](04_check_environment.py) · Run: `python lesson-13-modules-pip-venv\04_check_environment.py`

### `pip`: package installer
**`pip`** **PyPI** (Python Package Index, pypi.org) से libraries download करके install करता है:

| Command | क्या करता है |
|---|---|
| `pip install requests` | package install करता है |
| `pip install "requests>=2.31"` | minimum version install करता है |
| `pip install --upgrade requests` | update करता है |
| `pip uninstall requests` | हटाता है |
| `pip list` | installed packages दिखाता है |
| `pip show requests` | एक package की details |

💡 `python -m pip install ...` सबसे safe form है। यह उसी `python` का `pip` use करता है जिसे आप run कर रहे हैं।

### `venv`: हर project के लिए packages का अलग box
Virtual environment के बिना हर package **एक** shared Python में जाता है। Project A को `boto3` का version 1.30 चाहिए, project B को 1.35, और दोनों टकराते हैं। **Virtual environment** एक folder (`.venv`) है जिसमें उसका अपना private Python और अपने packages होते हैं, हर project के लिए एक।

**Windows पर set up करें** (PowerShell में, अपने project folder के अंदर):

```powershell
python -m venv .venv                  # 1. इसे बनाएँ (हर project में एक बार)
.venv\Scripts\Activate.ps1            # 2. इसे activate करें (हर नए terminal में)
python -m pip install -r requirements.txt   # 3. project के packages install करें
deactivate                            # काम खत्म होने पर
```

Active होने पर आपका prompt **`(.venv)`** से start होता है।

⚠️ अगर PowerShell कहे *"running scripts is disabled on this system"*, तो यह **एक बार** run करें, फिर दोबारा try करें:
```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```
(Command Prompt / `cmd` में इसकी जगह `.venv\Scripts\activate.bat` use करें। Mac/Linux पर: `source .venv/bin/activate`।)

💡 **VS Code:** `Ctrl + Shift + P` दबाएँ → *Python: Select Interpreter* → `.venv` वाला चुनें। फिर VS Code उसे अपने आप use करता है।

⚠️ **`.venv` को कभी git में commit न करें**। यह बड़ा होता है और आपके computer के लिए specific होता है। यह इस repo की `.gitignore` में पहले से है। कोई भी इसे `requirements.txt` से दोबारा बना सकता है।

### `requirements.txt`: shopping list
[`requirements.txt`](requirements.txt) उन packages की list है जो project को चाहिए, ताकि कोई भी उन्हें एक command में install कर सके:

```
pyyaml>=6.0
python-dotenv>=1.0
requests>=2.31
```

| Command | क्या करता है |
|---|---|
| `pip install -r requirements.txt` | list की हर चीज़ install करता है |
| `pip freeze` | हर installed package को उसके **exact** version के साथ print करता है |
| `pip freeze > requirements.txt` | वह exact list file में save करता है |

💡 `>=` का मतलब है "यह version या उससे नया"। Production apps के लिए teams अक्सर **exact** versions pin करती हैं (`==`), ताकि हर server same code चलाए।

**`04_check_environment.py` क्या दिखाता है**: पहले normal Python के साथ, फिर एक **नए, empty** venv के अंदर:

```
Inside a virtual environment: True
  MISSING  pyyaml         -         Lesson 11 (YAML)
  MISSING  python-dotenv  -         Lesson 13 (.env files)
  MISSING  requests       -         Lesson 14 (web APIs)
  MISSING  boto3          -         Lessons 17+ (AWS)
```

नया venv **empty** start होता है। पहले install किए गए packages भी उसमें नहीं होते। `pip install -r requirements.txt` के बाद पहले तीन `OK` बन जाते हैं। (boto3 Lesson 17 में आएगा।)

💡 `requests` install करने के बाद `pip freeze` run करें, तो आपको माँगे गए से **ज़्यादा** packages दिखेंगे (`certifi`, `idna`, `urllib3`...)। ये `requests` की अपनी **dependencies** हैं, जिन्हें `pip` अपने आप install करता है।

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** Python app की हर Dockerfile में `RUN pip install -r requirements.txt` होता है; CI pipelines हर run पर fresh environment बनाकर इससे install करती हैं
- **GenAI:** AI SDKs जल्दी-जल्दी बदलते हैं। Known-good versions वाली `requirements.txt` किसी update को आपकी app तोड़ने से रोकती है

---

## 5. Environment variables और `.env`

▶️ Code: [`05_env_variables.py`](05_env_variables.py) · Run: `python lesson-13-modules-pip-venv\05_env_variables.py` *(`python-dotenv` use करता है: `pip install python-dotenv`)*

**Environment variables** वो settings हैं जो आपके code के **बाहर** रहती हैं, system या terminal session में। Docker, Kubernetes, AWS Lambda और CI pipelines सब इसी तरह apps को settings और secrets देते हैं।

```python
import os
app_env = os.getenv("APP_ENV", "dev")           # value, या set न हो तो default
replicas = int(os.getenv("REPLICAS", "1"))      # हमेशा text → convert करें!
```

⚠️ **Values हमेशा text होती हैं**, और booleans में ध्यान रखना पड़ता है: text `"false"` एक non-empty string है, इसलिए `bool("false")` `True` है! इसकी जगह text compare करें:
```python
debug = os.getenv("DEBUG", "false").strip().lower() in ("1", "true", "yes", "on")
```

**PowerShell में एक set करें** (सिर्फ़ current terminal के लिए):
```powershell
$env:APP_ENV = "prod"
python lesson-13-modules-pip-venv\05_env_variables.py
Remove-Item Env:APP_ENV           # इसे unset करें
```

### `.env` files
हर बार `$env:...` type करना थकाने वाला है। **`.env`** file आपकी local settings को एक जगह रखती है:

```
APP_ENV=dev
REPLICAS=2
AI_API_KEY=replace-with-your-key
```

`python-dotenv` package इसे `os.environ` में load करता है:
```python
from dotenv import load_dotenv
load_dotenv()                     # current folder से .env पढ़ता है (या path दें)
os.getenv("AI_API_KEY")
```

🔐 **Secrets (API keys, passwords) के golden rules:**
1. इन्हें अपने code में **कभी** न लिखें
2. `.env` को git में **कभी** commit न करें, यह `.gitignore` में पहले से है
3. इसकी जगह fake values वाली **`.env.example`** commit करें, ताकि दूसरों को पता रहे कि कौन सी settings हैं
4. Full secret कभी print न करें, उसे mask करें: `sk-****abcd`

इस lesson की [`.env.example`](.env.example) यह pattern दिखाती है। अपनी values use करने के लिए इसे `.env` में copy करें (`Copy-Item .env.example .env`) और `.env` edit करें।

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** Kubernetes manifest में `env:` से settings देता है; AWS Lambda की configuration में "environment variables" होते हैं; AWS SDK खुद `AWS_REGION` और `AWS_PROFILE` environment से पढ़ता है
- **GenAI:** AI SDKs API keys environment variables से पढ़ते हैं, इसलिए key कभी आपके code या git में नहीं आती

---

## 6. Real-world example: environment से app settings

▶️ Code: [`06_real_world_example.py`](06_real_world_example.py) · Run: `python lesson-13-modules-pip-venv\06_real_world_example.py`

यह Lessons 08, 12 और 13 को एक साथ लाता है, बिल्कुल वैसे जैसे real apps startup पर अपनी settings load करते हैं:

| Step | Tools |
|---|---|
| अपने package के helpers use करना | `from mytools import clean_name, mask_secret, monthly_cost` |
| python-dotenv installed **हो तो** `.env` load करना | `try: from dotenv import load_dotenv` / `except ImportError` |
| Defaults के साथ settings पढ़ना और convert करना | `os.getenv(...)`, `int()`, `float()`, `to_bool()` |
| कुछ गलत हो तो साफ़ message के साथ **fail fast** | custom `SettingsError` |
| Settings safely दिखाना | `mask_secret(api_key)` |

```
Environment : dev (debug=True)
Replicas    : 2 -> $60.74/month
AI request  : {'model': 'small-model', 'temperature': 0.2}
API key     : *****************-key
Bucket name : dev-payments-api-logs
```

इसे तोड़कर देखें: `$env:APP_ENV = "qa"` → `Cannot start: APP_ENV must be one of ('dev', 'staging', 'prod'), got 'qa'`। Real environment variables `.env` की values पर **जीतते** हैं, इसलिए यह तब भी काम करता है जब `.env.example` में `dev` लिखा हो।

---

## ⚠️ Common mistakes

### 1. Package installed नहीं है (या किसी दूसरे Python में installed है)
```python
❌ import boto3
```
```
ModuleNotFoundError: No module named 'boto3'
```
✅ अपना venv activate करें, फिर `python -m pip install boto3`। अगर आपने इसे install **किया था**, तो शायद आप कोई दूसरा Python run कर रहे हैं। `sys.executable` (Part 4) और VS Code का selected interpreter check करें।

### 2. अपनी file का name standard module जैसा रखना 🔴 (confusing error!)
आप practice के लिए `random.py` बनाते हैं, फिर दूसरी file में:
```python
❌ import random
random.choice([1, 2])
```
```
AttributeError: module 'random' has no attribute 'choice' (consider renaming '...\random.py' since it has the same name as the standard library module named 'random' and prevents importing that standard library module)
```
✅ Python को पहले **आपकी** `random.py` मिल गई। उसका name बदलें (जैसे `random_practice.py`)। Files के नाम कभी `random.py`, `json.py`, `csv.py`, `time.py`, `email.py`, `test.py`... न रखें।

### 3. ऐसा name import करना जो exist नहीं करता (typo)
```python
❌ from mytools import monthly_costs
```
```
ImportError: cannot import name 'monthly_costs' from 'mytools' (...). Did you mean: 'monthly_cost'?
```

### 4. गलत folder से import करना
```python
❌ from mytools import monthly_cost      # ऐसे folder से run किया जिसमें mytools/ नहीं है
```
```
ModuleNotFoundError: No module named 'mytools'
```
✅ Python आपके modules को उस **script के बगल में** ढूँढता है जिसे आप run करते हैं। Script और package को same folder में रखें (जैसे यह lesson करता है)।

### 5. Missing environment variable को `[]` से पढ़ना
```python
❌ os.environ["AI_API_KEY"]
```
```
KeyError: 'AI_API_KEY'
```
✅ `os.getenv("AI_API_KEY")` `None` (या आपका default) return करता है। **Required** secrets के लिए उसे check करें और साफ़ error raise करें (Part 6)।

### 6. `"false"` truthy है 🔴 (कोई error नहीं, गलत setting!)
```python
❌ debug = bool(os.getenv("DEBUG", "false"))     # True!
```
```python
✅ debug = os.getenv("DEBUG", "false").strip().lower() in ("1", "true", "yes", "on")
```

### 7. Secrets commit करना 🔴 (कोई error नहीं, और बड़ी problem!)
❌ Code में लिखी API key, या GitHub पर push हुई `.env` file। Bots कुछ ही **minutes** में GitHub पर leaked keys scan कर लेते हैं, और leaked cloud या AI key से असली पैसे खर्च हो सकते हैं।
✅ Keys सिर्फ़ `.env` (git-ignored) या environment variables में। अगर कभी कोई key leak हो जाए, तो **उसे तुरंत revoke करें** और नई key बनाएँ। Commit delete करना काफ़ी नहीं है, क्योंकि वह git history में रह जाती है।

### 8. Venv activate करना भूल जाना 🔴 (कोई error नहीं, गलत जगह!)
आप नया terminal open करके `pip install ...` run करते हैं, लेकिन prompt में `(.venv)` नहीं दिखता, इसलिए package global Python में चला गया। ✅ हर नए terminal में पहले activate करें, और prompt में `(.venv)` check करें।

---

## Quick recap

| Concept | Example |
|---|---|
| Module import करना | `import math`, `from datetime import date`, `import statistics as stats` |
| अपना module | `cloud_utils.py` → `import cloud_utils` |
| Self-test guard | `if __name__ == "__main__":` |
| Package | folder + `__init__.py` → `from mytools import mask_secret` |
| Install | `python -m pip install requests` |
| Venv बनाना | `python -m venv .venv` |
| Activate (PowerShell) | `.venv\Scripts\Activate.ps1` |
| Project install करना | `pip install -r requirements.txt` |
| Exact versions | `pip freeze > requirements.txt` |
| Setting पढ़ना | `os.getenv("APP_ENV", "dev")` |
| एक set करना (PowerShell) | `$env:APP_ENV = "prod"` |
| `.env` load करना | `from dotenv import load_dotenv; load_dotenv()` |
| Secrets | `.env` (git-ignored) + `.env.example` (committed) |

---

## 🏋️ Exercises

हर file `lesson-13-modules-pip-venv` folder के अंदर बनाएँ और run करें। पहले खुद try करें, फिर solution check करें।

### Exercise 1 — Standard library का tour 🟢 Easy
`ex1_stdlib_tour.py` बनाएँ। `datetime`, `math`, `statistics` और `random` (`random.seed(7)` के साथ) use करके print करें:
```
Days until the exam: 51
Servers needed for 23 apps: 6
Mean: 322.5 ms | Median: 202.5 ms
On-call this week: Meera
```
ये values use करें: today = `date(2026, 12, 12)`, exam = `date(2027, 2, 1)`; 23 apps, हर server पर 4 apps; response times `[210, 180, 950, 200, 190, 205]`; on-call names `["Asha", "Ravi", "Meera", "Arjun"]`।

💡 ध्यान दें कि एक slow request (950 ms) **mean** को ऊपर खींच लेती है, जबकि **median** normal के आसपास रहता है। इसीलिए monitoring tools अक्सर median दिखाते हैं।

✅ Solution: [`solutions/ex1_stdlib_tour.py`](solutions/ex1_stdlib_tour.py)

### Exercise 2 — आपका अपना module 🟢 Easy
`text_helpers.py` नाम का module बनाएँ जिसमें `word_count(text)` और `shorten(text, limit=30)` हों (text बहुत लंबा हो तो उसे cut करके `...` add करे), साथ में `if __name__ == "__main__":` के नीचे एक छोटा self-test। फिर `ex2_my_module.py` बनाएँ जो इसे import करे और text `"Your pod restarts because it runs out of memory. Increase the memory limit."` के लिए print करे:
```
Words  : 13
Preview: Your pod restarts because it r...
Preview (50): Your pod restarts because it runs out of memory. I...
```

✅ Solution: [`solutions/text_helpers.py`](solutions/text_helpers.py) + [`solutions/ex2_my_module.py`](solutions/ex2_my_module.py)

### Exercise 3 — Environment variables से settings 🟡 Medium
`ex3_env_settings.py` बनाएँ जो `APP_ENV` (default `dev`, dev/staging/prod में से कोई होना चाहिए), `REPLICAS` (default `1`, whole number ≥ 1) और `DEBUG` (default `false`, proper boolean) पढ़े। **सारी** problems एक list में collect करें और उन्हें एक साथ print करें। कुछ भी set न होने पर:
```
APP_ENV  : dev
REPLICAS : 1
DEBUG    : False
```
फिर PowerShell में `$env:APP_ENV="qa"; $env:REPLICAS="abc"` try करें और check करें कि **दोनों** errors आते हैं:
```
Invalid settings:
  - APP_ENV must be one of ('dev', 'staging', 'prod')
  - REPLICAS must be a whole number, got 'abc'
```
✅ Solution: [`solutions/ex3_env_settings.py`](solutions/ex3_env_settings.py)

### Exercise 4 — `requirements.txt` check करना 🟡 Medium
`ex4_requirements_check.py` बनाएँ। इस lesson की `requirements.txt` पढ़ें, comments और empty lines skip करें, हर package का name निकालें (`>=` या `==` से पहले वाला part), और `importlib.metadata.version(name)` से check करें कि वह installed है या नहीं:
```
OK       pyyaml         installed 6.0.3   (wanted pyyaml>=6.0)
OK       python-dotenv  installed 1.2.3   (wanted python-dotenv>=1.0)
OK       requests       installed 2.34.2   (wanted requests>=2.31)

3 installed, 0 missing
```
(आपके version numbers अलग हो सकते हैं।) फिर इसे एक **नए, empty venv** में try करें और check करें कि तीनों `MISSING` दिखते हैं।

💡 Package installed न हो तो `metadata.version()` `metadata.PackageNotFoundError` raise करता है, उसे catch करें (Lesson 12)।

✅ Solution: [`solutions/ex4_requirements_check.py`](solutions/ex4_requirements_check.py)

### Exercise 5 — अपना package बनाना 🔴 Hard
`costkit/` package बनाएँ:
```
costkit/
├── __init__.py     # load_prices और monthly_cost को costkit.<name> की तरह available करे
├── pricing.py      # load_prices(path) और monthly_cost(prices, server_type, count=1)
└── prices.json     # {"t3.small": 0.0208, "t3.medium": 0.0416, "m5.large": 0.096}
```
- `load_prices()` default में package folder से `prices.json` load करे (`Path(__file__).parent / "prices.json"`)
- `monthly_cost()` unknown server type पर साफ़ `KeyError` raise करे, और hours को environment variable `HOURS_PER_MONTH` से पढ़े (default `730`)

फिर `ex5_use_costkit.py` (`costkit` folder के बगल में) print करे:
```
Server types: ['m5.large', 't3.medium', 't3.small']
3 x t3.medium $  91.10/month
2 x m5.large  $ 140.16/month
Error: unknown server type 'x9.huge'; choose from ['m5.large', 't3.medium', 't3.small']
Dev hours only: 3 x t3.medium $27.46/month
```
💡 Last line के लिए, `monthly_cost` को दोबारा call करने से पहले script के अंदर `os.environ["HOURS_PER_MONTH"] = "220"` set करें।

✅ Solution: [`solutions/costkit/`](solutions/costkit/) + [`solutions/ex5_use_costkit.py`](solutions/ex5_use_costkit.py)

---

➡️ **Next:** Lesson 14 — `requests` के साथ web APIs: internet पर services से बात करना
