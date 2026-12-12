# Lesson 13 — Interview Questions & Answers

🌐 **English** | [हिंदी](interview-questions.hi.md) · ⬅️ [Back to lesson](README.md)

Levels: 🟢 Basic · 🟡 Intermediate · 🔴 Tricky

---

### 1. What is the difference between a module, a package and a library? 🟢

<details>
<summary>👀 Show answer</summary>

- **Module** — a single `.py` file
- **Package** — a folder of modules with an `__init__.py` file
- **Library** — an informal word for a collection of packages/modules you install and reuse (e.g. `requests`, `boto3`)

</details>

---

### 2. What are the different ways to import? 🟢

<details>
<summary>👀 Show answer</summary>

```python
import math                       # use as math.ceil()
from math import ceil             # use as ceil()
import statistics as stats        # use as stats.mean()
from math import *                # imports everything — avoid it
```

</details>

---

### 3. Why is `from module import *` discouraged? 🟡

<details>
<summary>👀 Show answer</summary>

It dumps every public name into your file, so you can't tell where a name came from, and it can silently **overwrite** your own variables or names from other imports. Explicit imports are clearer and safer.

</details>

---

### 4. What does `if __name__ == "__main__":` do? 🟢

<details>
<summary>👀 Show answer</summary>

`__name__` is `"__main__"` when a file is **run directly**, and the module's name when it's **imported**. Code under the guard runs only when you run the file — so a module can include a self-test or a CLI without it running on import.

</details>

---

### 5. What is `__init__.py` for? 🟡

<details>
<summary>👀 Show answer</summary>

It marks a folder as a regular package and runs when the package is first imported. It's often used to expose the most useful names at the top level (`from mytools import monthly_cost`) and to define `__all__`.

</details>

---

### 6. How does Python find a module when you import it? 🔴

<details>
<summary>👀 Show answer</summary>

It searches the folders listed in `sys.path`, in order:
1. the folder of the script being run
2. folders in the `PYTHONPATH` environment variable (if set)
3. the standard library
4. `site-packages` — where `pip` installs packages (inside the venv, if one is active)

The **first** match wins, which is why a file named `random.py` next to your script hides the real `random` module.

</details>

---

### 7. What is `pip`? What is PyPI? 🟢

<details>
<summary>👀 Show answer</summary>

`pip` is Python's package installer. **PyPI** (pypi.org, the Python Package Index) is the public repository it downloads packages from.

</details>

---

### 8. Why use `python -m pip install` instead of just `pip install`? 🟡

<details>
<summary>👀 Show answer</summary>

`python -m pip` guarantees you use the `pip` that belongs to **that** Python. With several Pythons or venvs on one machine, a plain `pip` might install into a different one than the `python` you run.

</details>

---

### 9. What is a virtual environment, and why use one? 🟢

<details>
<summary>👀 Show answer</summary>

A folder with its own Python and its own installed packages, separate for each project. It avoids version conflicts between projects, keeps the global Python clean, and makes the project reproducible — anyone can recreate it from `requirements.txt`.

</details>

---

### 10. How do you create and activate a venv on Windows? 🟢

<details>
<summary>👀 Show answer</summary>

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1          # PowerShell
.venv\Scripts\activate.bat          # Command Prompt
```
On Mac/Linux: `source .venv/bin/activate`. Exit with `deactivate`.

</details>

---

### 11. Should you commit the `.venv` folder to git? 🟢

<details>
<summary>👀 Show answer</summary>

No. It's large, contains files specific to your OS and machine, and can be recreated anytime with `pip install -r requirements.txt`. Add it to `.gitignore`.

</details>

---

### 12. What is `requirements.txt`? What's the difference between `>=` and `==`? 🟡

<details>
<summary>👀 Show answer</summary>

A file listing the packages a project needs, installed with `pip install -r requirements.txt`.
- `requests>=2.31` — any version from 2.31 up (flexible, but builds can change over time)
- `requests==2.34.2` — exactly that version (reproducible)

Production apps usually pin exact versions (often generated with `pip freeze`, or tools like `pip-tools`, Poetry or uv that manage a lock file).

</details>

---

### 13. What does `pip freeze` show that `requirements.txt` might not? 🟡

<details>
<summary>👀 Show answer</summary>

**Every** installed package with its exact version — including **transitive dependencies** (packages your packages need, like `urllib3` for `requests`).

</details>

---

### 14. What is an environment variable? 🟢

<details>
<summary>👀 Show answer</summary>

A named setting stored outside your code, in the operating system or process environment. Read it in Python with `os.getenv("NAME", default)` or `os.environ["NAME"]`. Values are always strings.

</details>

---

### 15. What is the difference between `os.getenv("X")` and `os.environ["X"]`? 🟢

<details>
<summary>👀 Show answer</summary>

`os.getenv("X")` returns `None` (or a default) if the variable is missing. `os.environ["X"]` raises a `KeyError`.

</details>

---

### 16. Why is `bool(os.getenv("DEBUG"))` a bug? 🔴

<details>
<summary>👀 Show answer</summary>

Environment variables are strings, and any non-empty string is truthy — so `"false"`, `"0"` and `"no"` all become `True`. Compare the text: `value.strip().lower() in ("1", "true", "yes", "on")`.

</details>

---

### 17. What is a `.env` file? What is `.env.example`? 🟢

<details>
<summary>👀 Show answer</summary>

- `.env` — a local file with `KEY=VALUE` settings and secrets, loaded by `python-dotenv`. It must be in `.gitignore`.
- `.env.example` — a committed template with the same keys but **fake** values, so others know which settings to create.

</details>

---

### 18. Does `load_dotenv()` overwrite variables that are already set? 🔴

<details>
<summary>👀 Show answer</summary>

No — by default, existing environment variables **win** (`override=False`). That lets the real environment (a server, CI, Kubernetes) override local `.env` values. Use `load_dotenv(override=True)` to change that.

</details>

---

### 19. A teammate accidentally pushed an API key to GitHub. What should you do? 🔴

<details>
<summary>👀 Show answer</summary>

1. **Revoke/rotate the key immediately** in the provider's console — assume it's already stolen (bots scan GitHub within minutes)
2. Create a new key and store it in `.env` / a secrets manager
3. Remove it from the code and, if needed, from git history — but rotating the key is what actually protects you
4. Check usage logs and billing for misuse

</details>

---

## 🌍 Real-world scenario questions

### 20. `import boto3` fails with `ModuleNotFoundError`, but you're sure you installed it. What do you check? 🟡

<details>
<summary>👀 Show answer</summary>

1. Is the venv **activated**? (Prompt shows `(.venv)`?)
2. Run `python -c "import sys; print(sys.executable)"` — is it the venv's Python?
3. Run `python -m pip show boto3` with **that** Python
4. In VS Code, check the selected interpreter

Almost always, the package was installed into a different Python than the one running the code.

</details>

### 21. How should a containerised Python app get its database password? 🟡

<details>
<summary>👀 Show answer</summary>

From an **environment variable** (or a mounted secret file) injected at runtime — in Kubernetes via a `Secret` referenced in the pod's `env`, on AWS via Secrets Manager or Parameter Store. Never bake it into the image or the code.

</details>

### 22. Your app works locally but fails in CI with a different library version. How do you prevent this? 🟡

<details>
<summary>👀 Show answer</summary>

Pin exact versions (`==`) in `requirements.txt` (or use a lock file), create a fresh venv in CI, and install from that file. Then local and CI use the same versions.

</details>

### 23. How would you structure a small GenAI app's code? 🟡

<details>
<summary>👀 Show answer</summary>

As a package of focused modules, for example:
```
app/
├── __init__.py
├── config.py     # load settings from env / .env
├── prompts.py    # prompt templates
├── llm.py        # the function that calls the AI model (with retries)
└── main.py       # entry point with if __name__ == "__main__":
requirements.txt
.env.example
```

</details>
