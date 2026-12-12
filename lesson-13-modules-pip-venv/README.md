# Lesson 13 — Modules, `pip` and Virtual Environments

🌐 **English** | [हिंदी](README.hi.md)

🎯 **Interview prep:** [Interview questions & answers](interview-questions.md) for this lesson

So far you've used only what comes **with** Python. But real cloud and AI work needs libraries made by others: **boto3** for AWS, the Google Cloud libraries, AI SDKs, `requests` for web APIs. This lesson teaches you how to:
- **import** code — from Python's standard library, your own files, and your own packages
- **install** libraries with `pip`
- keep each project's libraries separate with a **virtual environment** (`venv`)
- keep settings and **secrets** (API keys) out of your code with environment variables and `.env` files

Everything after this lesson (boto3, Bedrock, Vertex AI, FastAPI) depends on it.

| # | Topic | File |
|---|---|---|
| 1 | Importing modules | [`01_importing_modules.py`](01_importing_modules.py) |
| 2 | Your own module | [`02_your_own_module.py`](02_your_own_module.py) + [`cloud_utils.py`](cloud_utils.py) |
| 3 | Packages (a folder of modules) | [`03_using_a_package.py`](03_using_a_package.py) + [`mytools/`](mytools/) |
| 4 | `pip`, `venv` and `requirements.txt` | [`04_check_environment.py`](04_check_environment.py) + [`requirements.txt`](requirements.txt) |
| 5 | Environment variables and `.env` | [`05_env_variables.py`](05_env_variables.py) + [`.env.example`](.env.example) |
| 6 | Real-world example | [`06_real_world_example.py`](06_real_world_example.py) |

```powershell
python lesson-13-modules-pip-venv\01_importing_modules.py
```

---

## 1. Importing modules

▶️ Code: [`01_importing_modules.py`](01_importing_modules.py) · Run: `python lesson-13-modules-pip-venv\01_importing_modules.py`

A **module** is a Python file full of ready-made code. Python comes with hundreds of them — the **standard library**. You've already used `json`, `csv`, `time` and `pathlib`.

Three ways to import:

| Style | Code | Then use |
|---|---|---|
| Whole module | `import math` | `math.ceil(7 / 3)` |
| Only some names | `from datetime import date, timedelta` | `date(2026, 12, 12)` |
| With a nickname | `import statistics as stats` | `stats.mean(values)` |

Useful standard-library modules:

| Module | For | Example |
|---|---|---|
| `math` | maths | `math.ceil(7 / 3)` → `3` (round **up**) |
| `datetime` | dates and times | `date.today()`, `timedelta(days=30)` |
| `statistics` | averages | `stats.mean(...)`, `stats.median(...)` |
| `random` | random choices | `random.choice(regions)` |
| `os` | the operating system, environment variables | `os.getenv("APP_ENV")` |
| `sys` | the running Python | `sys.executable`, `sys.version` |
| `json`, `csv`, `pathlib`, `time` | Lessons 10–12 | — |

💡 Put all `import` lines at the **top** of the file — it shows at a glance what the file depends on.

💡 Explore any module: `dir(math)` lists its names, `help(math.ceil)` shows the documentation.

### 🌍 Where is this used in real projects?
- **Cloud:** `math.ceil(requests_per_second / capacity_per_server)` to size a cluster; `datetime` to find certificates that expire soon
- **GenAI:** `statistics.mean(latencies)` to measure how fast your AI app responds

---

## 2. Your own module

▶️ Code: [`02_your_own_module.py`](02_your_own_module.py) · Run: `python lesson-13-modules-pip-venv\02_your_own_module.py`

**Any `.py` file is a module.** [`cloud_utils.py`](cloud_utils.py) contains functions and constants. Any file **in the same folder** can import them:

```python
import cloud_utils
cloud_utils.monthly_cost(0.096, 2)

from cloud_utils import monthly_cost, VALID_ENVS
```

Now the `if __name__ == "__main__":` guard from Lesson 09 makes full sense:

| You... | `__name__` inside `cloud_utils.py` is | The guarded block |
|---|---|---|
| run `python cloud_utils.py` | `"__main__"` | ✅ runs (self-test) |
| `import cloud_utils` from another file | `"cloud_utils"` | ❌ doesn't run |

So a module can contain a quick self-test that never runs when others import it.

⚠️ Module names must be valid Python names: `cloud_utils.py` ✅ — `02_helpers.py` ❌ (can't start with a number) — `cloud-utils.py` ❌ (no `-`). That's why the lesson files (`01_...`) can't be imported, but `cloud_utils.py` can.

### 🌍 Where is this used in real projects?
- **Cloud:** one `aws_helpers.py` with your common functions (tagging, naming, cost), imported by all your scripts — fix a bug once, every script gets it
- **GenAI:** `prompts.py` holds all your prompt templates; `ai_client.py` holds the function that calls the model

---

## 3. Packages (a folder of modules)

▶️ Code: [`03_using_a_package.py`](03_using_a_package.py) · Run: `python lesson-13-modules-pip-venv\03_using_a_package.py`

When you have many modules, group them in a **package**: a **folder** with an `__init__.py` file inside.

```
mytools/
├── __init__.py      # makes the folder a package
├── costs.py         # monthly_cost(), yearly_cost()
└── text.py          # clean_name(), mask_secret()
```

```python
from mytools.costs import HOURS_PER_MONTH          # from a module inside the package
from mytools import monthly_cost, mask_secret      # from the package (via __init__.py)
import mytools as mt                               # the whole package
```

`__init__.py` runs when the package is imported. Here it imports the most useful functions, so users can write `from mytools import monthly_cost` instead of `from mytools.costs import monthly_cost`.

💡 Every library you install with `pip` — `requests`, `boto3`, `yaml` — is a package like this, just bigger.

### 🌍 Where is this used in real projects?
- **Cloud:** a team's internal toolkit: `platform_tools/aws.py`, `platform_tools/k8s.py`, `platform_tools/alerts.py`
- **GenAI:** an AI app split into `app/prompts.py`, `app/llm.py`, `app/rag.py`, `app/api.py`

---

## 4. `pip`, `venv` and `requirements.txt`

▶️ Code: [`04_check_environment.py`](04_check_environment.py) · Run: `python lesson-13-modules-pip-venv\04_check_environment.py`

### `pip` — the package installer
**`pip`** downloads libraries from **PyPI** (the Python Package Index, pypi.org) and installs them:

| Command | Does |
|---|---|
| `pip install requests` | install a package |
| `pip install "requests>=2.31"` | install a minimum version |
| `pip install --upgrade requests` | update it |
| `pip uninstall requests` | remove it |
| `pip list` | show installed packages |
| `pip show requests` | details about one package |

💡 `python -m pip install ...` is the safest form — it uses the `pip` that belongs to the `python` you're running.

### `venv` — a separate box of packages for each project
Without a virtual environment, every package goes into **one** shared Python. Project A needs `boto3` version 1.30, project B needs 1.35 — they clash. A **virtual environment** is a folder (`.venv`) with its own private Python and its own packages, one per project.

**Set it up on Windows** (in PowerShell, inside your project folder):

```powershell
python -m venv .venv                  # 1. create it (once per project)
.venv\Scripts\Activate.ps1            # 2. activate it (every new terminal)
python -m pip install -r requirements.txt   # 3. install the project's packages
deactivate                            # when you're done
```

When it's active, your prompt starts with **`(.venv)`**.

⚠️ If PowerShell says *"running scripts is disabled on this system"*, run this **once**, then try again:
```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```
(In Command Prompt / `cmd`, use `.venv\Scripts\activate.bat` instead. On Mac/Linux: `source .venv/bin/activate`.)

💡 **VS Code:** press `Ctrl + Shift + P` → *Python: Select Interpreter* → pick the one in `.venv`. VS Code then uses it automatically.

⚠️ **Never commit `.venv`** to git — it's big and specific to your computer. It's already in this repo's `.gitignore`. Anyone can rebuild it from `requirements.txt`.

### `requirements.txt` — the shopping list
[`requirements.txt`](requirements.txt) lists the packages a project needs, so anyone can install them in one command:

```
pyyaml>=6.0
python-dotenv>=1.0
requests>=2.31
```

| Command | Does |
|---|---|
| `pip install -r requirements.txt` | install everything in the list |
| `pip freeze` | print every installed package with its **exact** version |
| `pip freeze > requirements.txt` | save that exact list to the file |

💡 `>=` means "this version or newer". For production apps, teams often pin **exact** versions (`==`) so every server runs the same code.

**What `04_check_environment.py` shows** — first with the normal Python, then inside a **new, empty** venv:

```
Inside a virtual environment: True
  MISSING  pyyaml         -         Lesson 11 (YAML)
  MISSING  python-dotenv  -         Lesson 13 (.env files)
  MISSING  requests       -         Lesson 14 (web APIs)
  MISSING  boto3          -         Lessons 17+ (AWS)
```

A new venv starts **empty** — even packages you installed earlier aren't there. After `pip install -r requirements.txt`, the first three become `OK`. (boto3 comes in Lesson 17.)

💡 Run `pip freeze` after installing `requests` and you'll see **more** packages than you asked for (`certifi`, `idna`, `urllib3`...). Those are `requests`'s own **dependencies** — `pip` installs them automatically.

### 🌍 Where is this used in real projects?
- **Cloud:** every Dockerfile for a Python app has `RUN pip install -r requirements.txt`; CI pipelines create a fresh environment and install from it on every run
- **GenAI:** AI SDKs change quickly — a `requirements.txt` with known-good versions stops an update from breaking your app

---

## 5. Environment variables and `.env`

▶️ Code: [`05_env_variables.py`](05_env_variables.py) · Run: `python lesson-13-modules-pip-venv\05_env_variables.py` *(uses `python-dotenv`: `pip install python-dotenv`)*

**Environment variables** are settings that live **outside** your code — in the system or the terminal session. Docker, Kubernetes, AWS Lambda and CI pipelines all pass settings and secrets to apps this way.

```python
import os
app_env = os.getenv("APP_ENV", "dev")           # value, or the default if it's not set
replicas = int(os.getenv("REPLICAS", "1"))      # always text → convert!
```

⚠️ **Values are always text** — and booleans need care: the text `"false"` is a non-empty string, so `bool("false")` is `True`! Compare the text instead:
```python
debug = os.getenv("DEBUG", "false").strip().lower() in ("1", "true", "yes", "on")
```

**Set one in PowerShell** (for the current terminal only):
```powershell
$env:APP_ENV = "prod"
python lesson-13-modules-pip-venv\05_env_variables.py
Remove-Item Env:APP_ENV           # unset it
```

### `.env` files
Typing `$env:...` every time is tiring. A **`.env`** file keeps your local settings in one place:

```
APP_ENV=dev
REPLICAS=2
AI_API_KEY=replace-with-your-key
```

The `python-dotenv` package loads it into `os.environ`:
```python
from dotenv import load_dotenv
load_dotenv()                     # reads .env from the current folder (or give it a path)
os.getenv("AI_API_KEY")
```

🔐 **The golden rules for secrets (API keys, passwords):**
1. **Never** write them in your code
2. **Never** commit `.env` to git — it's already in `.gitignore`
3. Commit a **`.env.example`** with fake values instead, so others know which settings exist
4. Never print a full secret — mask it: `sk-****abcd`

This lesson's [`.env.example`](.env.example) shows the pattern. To use your own values, copy it to `.env` (`Copy-Item .env.example .env`) and edit `.env`.

### 🌍 Where is this used in real projects?
- **Cloud:** Kubernetes passes settings with `env:` in the manifest; AWS Lambda has "environment variables" in its configuration; the AWS SDK itself reads `AWS_REGION` and `AWS_PROFILE` from the environment
- **GenAI:** AI SDKs read API keys from environment variables — so the key never appears in your code or in git

---

## 6. Real-world example: app settings from the environment

▶️ Code: [`06_real_world_example.py`](06_real_world_example.py) · Run: `python lesson-13-modules-pip-venv\06_real_world_example.py`

This brings together Lessons 08, 12 and 13 — the way real apps load their settings at startup:

| Step | Tools |
|---|---|
| Use helpers from your own package | `from mytools import clean_name, mask_secret, monthly_cost` |
| Load `.env` **if** python-dotenv is installed | `try: from dotenv import load_dotenv` / `except ImportError` |
| Read and convert settings, with defaults | `os.getenv(...)`, `int()`, `float()`, `to_bool()` |
| **Fail fast** with a clear message if something is wrong | custom `SettingsError` |
| Show settings safely | `mask_secret(api_key)` |

```
Environment : dev (debug=True)
Replicas    : 2 -> $60.74/month
AI request  : {'model': 'small-model', 'temperature': 0.2}
API key     : *****************-key
Bucket name : dev-payments-api-logs
```

Try breaking it: `$env:APP_ENV = "qa"` → `Cannot start: APP_ENV must be one of ('dev', 'staging', 'prod'), got 'qa'`. Real environment variables **win** over values from `.env`, so this works even though `.env.example` says `dev`.

---

## ⚠️ Common mistakes

### 1. The package isn't installed (or is installed in a different Python)
```python
❌ import boto3
```
```
ModuleNotFoundError: No module named 'boto3'
```
✅ Activate your venv, then `python -m pip install boto3`. If you **did** install it, you're probably running a different Python — check `sys.executable` (Part 4) and VS Code's selected interpreter.

### 2. Naming your file like a standard module 🔴 (confusing error!)
You create `random.py` for practice, then in another file:
```python
❌ import random
random.choice([1, 2])
```
```
AttributeError: module 'random' has no attribute 'choice' (consider renaming '...\random.py' since it has the same name as the standard library module named 'random' and prevents importing that standard library module)
```
✅ Python found **your** `random.py` first. Rename it (e.g. `random_practice.py`). Never name files `random.py`, `json.py`, `csv.py`, `time.py`, `email.py`, `test.py`...

### 3. Importing a name that doesn't exist (typo)
```python
❌ from mytools import monthly_costs
```
```
ImportError: cannot import name 'monthly_costs' from 'mytools' (...). Did you mean: 'monthly_cost'?
```

### 4. Importing from the wrong folder
```python
❌ from mytools import monthly_cost      # run from a folder that has no mytools/
```
```
ModuleNotFoundError: No module named 'mytools'
```
✅ Python looks for your modules next to the **script you run**. Keep the script and the package in the same folder (like this lesson does).

### 5. Reading a missing environment variable with `[]`
```python
❌ os.environ["AI_API_KEY"]
```
```
KeyError: 'AI_API_KEY'
```
✅ `os.getenv("AI_API_KEY")` returns `None` (or your default). For **required** secrets, check it and raise a clear error (Part 6).

### 6. `"false"` is truthy 🔴 (no error, wrong setting!)
```python
❌ debug = bool(os.getenv("DEBUG", "false"))     # True!
```
```python
✅ debug = os.getenv("DEBUG", "false").strip().lower() in ("1", "true", "yes", "on")
```

### 7. Committing secrets 🔴 (no error — and a big problem!)
❌ An API key written in your code, or a `.env` file pushed to GitHub. Bots scan GitHub for leaked keys within **minutes**, and a leaked cloud or AI key can cost real money.
✅ Keys only in `.env` (git-ignored) or environment variables. If a key ever leaks: **revoke it immediately** and create a new one — deleting the commit is not enough, because it stays in the git history.

### 8. Forgetting to activate the venv 🔴 (no error, wrong place!)
You open a new terminal and run `pip install ...` — but the prompt doesn't show `(.venv)`, so the package went into the global Python. ✅ Activate first in every new terminal, and check for `(.venv)` in the prompt.

---

## Quick recap

| Concept | Example |
|---|---|
| Import a module | `import math`, `from datetime import date`, `import statistics as stats` |
| Your own module | `cloud_utils.py` → `import cloud_utils` |
| Self-test guard | `if __name__ == "__main__":` |
| Package | folder + `__init__.py` → `from mytools import mask_secret` |
| Install | `python -m pip install requests` |
| Create venv | `python -m venv .venv` |
| Activate (PowerShell) | `.venv\Scripts\Activate.ps1` |
| Install the project | `pip install -r requirements.txt` |
| Exact versions | `pip freeze > requirements.txt` |
| Read a setting | `os.getenv("APP_ENV", "dev")` |
| Set one (PowerShell) | `$env:APP_ENV = "prod"` |
| Load `.env` | `from dotenv import load_dotenv; load_dotenv()` |
| Secrets | `.env` (git-ignored) + `.env.example` (committed) |

---

## 🏋️ Exercises

Create each file inside the `lesson-13-modules-pip-venv` folder and run it. Try first, then check the solution.

### Exercise 1 — A tour of the standard library 🟢 Easy
Create `ex1_stdlib_tour.py`. Using `datetime`, `math`, `statistics` and `random` (with `random.seed(7)`), print:
```
Days until the exam: 51
Servers needed for 23 apps: 6
Mean: 322.5 ms | Median: 202.5 ms
On-call this week: Meera
```
Use: today = `date(2026, 12, 12)`, exam = `date(2027, 2, 1)`; 23 apps, 4 apps per server; response times `[210, 180, 950, 200, 190, 205]`; on-call names `["Asha", "Ravi", "Meera", "Arjun"]`.

💡 Notice how one slow request (950 ms) pulls the **mean** up, while the **median** stays close to normal — that's why monitoring tools often show the median.

✅ Solution: [`solutions/ex1_stdlib_tour.py`](solutions/ex1_stdlib_tour.py)

### Exercise 2 — Your own module 🟢 Easy
Create a module `text_helpers.py` with `word_count(text)` and `shorten(text, limit=30)` (cut the text and add `...` if it's too long), plus a small self-test under `if __name__ == "__main__":`. Then create `ex2_my_module.py` that imports it and prints:
```
Words  : 13
Preview: Your pod restarts because it r...
Preview (50): Your pod restarts because it runs out of memory. I...
```
for the text `"Your pod restarts because it runs out of memory. Increase the memory limit."`

✅ Solution: [`solutions/text_helpers.py`](solutions/text_helpers.py) + [`solutions/ex2_my_module.py`](solutions/ex2_my_module.py)

### Exercise 3 — Settings from environment variables 🟡 Medium
Create `ex3_env_settings.py` that reads `APP_ENV` (default `dev`, must be dev/staging/prod), `REPLICAS` (default `1`, a whole number ≥ 1) and `DEBUG` (default `false`, a proper boolean). Collect **all** problems in a list and print them together. With nothing set:
```
APP_ENV  : dev
REPLICAS : 1
DEBUG    : False
```
Then in PowerShell try `$env:APP_ENV="qa"; $env:REPLICAS="abc"` and check you get **both** errors:
```
Invalid settings:
  - APP_ENV must be one of ('dev', 'staging', 'prod')
  - REPLICAS must be a whole number, got 'abc'
```
✅ Solution: [`solutions/ex3_env_settings.py`](solutions/ex3_env_settings.py)

### Exercise 4 — Check `requirements.txt` 🟡 Medium
Create `ex4_requirements_check.py`. Read this lesson's `requirements.txt`, skip comments and empty lines, get each package name (the part before `>=` or `==`), and use `importlib.metadata.version(name)` to check whether it's installed:
```
OK       pyyaml         installed 6.0.3   (wanted pyyaml>=6.0)
OK       python-dotenv  installed 1.2.3   (wanted python-dotenv>=1.0)
OK       requests       installed 2.34.2   (wanted requests>=2.31)

3 installed, 0 missing
```
(Your version numbers may differ.) Then try it inside a **new, empty venv** and check that all three show `MISSING`.

💡 `metadata.version()` raises `metadata.PackageNotFoundError` when a package isn't installed — catch it (Lesson 12).

✅ Solution: [`solutions/ex4_requirements_check.py`](solutions/ex4_requirements_check.py)

### Exercise 5 — Build your own package 🔴 Hard
Build a package `costkit/`:
```
costkit/
├── __init__.py     # makes load_prices and monthly_cost available as costkit.<name>
├── pricing.py      # load_prices(path) and monthly_cost(prices, server_type, count=1)
└── prices.json     # {"t3.small": 0.0208, "t3.medium": 0.0416, "m5.large": 0.096}
```
- `load_prices()` loads `prices.json` from the package folder by default (`Path(__file__).parent / "prices.json"`)
- `monthly_cost()` raises a clear `KeyError` for an unknown server type, and reads the hours from the environment variable `HOURS_PER_MONTH` (default `730`)

Then `ex5_use_costkit.py` (next to the `costkit` folder) prints:
```
Server types: ['m5.large', 't3.medium', 't3.small']
3 x t3.medium $  91.10/month
2 x m5.large  $ 140.16/month
Error: unknown server type 'x9.huge'; choose from ['m5.large', 't3.medium', 't3.small']
Dev hours only: 3 x t3.medium $27.46/month
```
💡 For the last line, set `os.environ["HOURS_PER_MONTH"] = "220"` inside the script before calling `monthly_cost` again.

✅ Solution: [`solutions/costkit/`](solutions/costkit/) + [`solutions/ex5_use_costkit.py`](solutions/ex5_use_costkit.py)

---

➡️ **Next:** Lesson 14 — Web APIs with `requests`: talking to services on the internet
