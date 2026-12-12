# Lesson 01 — Interview Questions & Answers

🌐 **English** | [हिंदी](interview-questions.hi.md) · ⬅️ [Back to lesson](README.md)

Levels: 🟢 Basic · 🟡 Intermediate · 🔴 Tricky

---

### 1. What is Python? 🟢

<details>
<summary>👀 Show answer</summary>

Python is a **high-level, general-purpose programming language** known for simple, readable syntax. It's used for automation, web apps, data analysis, cloud scripting and AI/ML.

</details>

---

### 2. Why is Python so popular for AI and cloud work? 🟢

<details>
<summary>👀 Show answer</summary>

- Easy to read and write, so you build things fast
- Huge library ecosystem: AI (`pandas`, `numpy`, PyTorch), cloud (`boto3` for AWS, Google Cloud SDK), web (`FastAPI`)
- AI services like Amazon Bedrock and Google Vertex AI provide official Python SDKs
- Large community, so most problems already have answers online

</details>

---

### 3. Is Python compiled or interpreted? 🟡

<details>
<summary>👀 Show answer</summary>

Usually called **interpreted**: you run the `.py` file directly, without a separate build step.
Behind the scenes, Python first converts your code to **bytecode** (`.pyc` files in `__pycache__`), and the Python Virtual Machine runs that bytecode line by line.

</details>

---

### 4. How does Python run a file? 🟢

<details>
<summary>👀 Show answer</summary>

**From top to bottom, one line at a time.** If a line has an error, Python stops there, and lines below it don't run.

</details>

---

### 5. What is a `.py` file? 🟢

<details>
<summary>👀 Show answer</summary>

A plain text file containing Python code. Run it with:
```powershell
python hello.py
```

</details>

---

### 6. What does `print()` do? 🟢

<details>
<summary>👀 Show answer</summary>

It shows output on the screen. It can print several values separated by commas, and adds a space between them:
```python
print("Hello,", "Alex")   # Hello, Alex
```

</details>

---

### 7. How do you write comments in Python? 🟢

<details>
<summary>👀 Show answer</summary>

With `#`. Python ignores everything after `#` on that line:
```python
# This is a comment
print("Hi")   # this is also a comment
```
Python has no special multi-line comment syntax — use `#` on each line. Triple-quoted strings (`"""..."""`) are used as **docstrings** to document functions (you'll see them later).

</details>

---

### 8. Single quotes or double quotes — which is correct? 🟢

<details>
<summary>👀 Show answer</summary>

Both work and mean the same: `'Alex'` and `"Alex"`.
Use one to wrap text that contains the other: `"It's working"`.

</details>

---

### 9. What is PATH, and why tick "Add python.exe to PATH" on Windows? 🟡

<details>
<summary>👀 Show answer</summary>

PATH is a list of folders where Windows looks for programs when you type a command.
If Python's folder isn't in PATH, typing `python` in PowerShell gives *"not recognized"* or opens the Microsoft Store.

</details>

---

### 10. What is the difference between `python` and `py` on Windows? 🟡

<details>
<summary>👀 Show answer</summary>

- `python` runs the Python found in PATH
- `py` is the **Python Launcher for Windows**. It works even if PATH isn't set and can pick a version: `py -3.13 hello.py`

</details>

---

### 11. What is the difference between a syntax error and a runtime error? 🟡

<details>
<summary>👀 Show answer</summary>

- **Syntax error:** the code breaks Python's grammar, so **nothing runs**. Example: `print("Hi"` (missing `)`)
- **Runtime error (exception):** the code is valid, but fails while running. Example: `print(name)` when `name` was never created → `NameError`

</details>

---

### 12. Python 2 vs Python 3? 🟢

<details>
<summary>👀 Show answer</summary>

Python 2 reached end of life in **2020** and gets no updates. Always use **Python 3**.
A visible difference: in Python 2, `print "Hi"` worked; in Python 3, `print` is a function: `print("Hi")`.

</details>

---

### 13. What is an IDE or code editor? Why use VS Code? 🟢

<details>
<summary>👀 Show answer</summary>

A tool for writing code. VS Code with the Python extension gives syntax colours, auto-complete, error highlighting, a built-in terminal and debugging, which makes learning and finding mistakes easier.

</details>

---

## 🌍 Real-world scenario questions

### 14. A teammate says "`python` is not recognized" on their Windows laptop. What do you check? 🟡

<details>
<summary>👀 Show answer</summary>

1. Is Python installed? Try `py --version`.
2. Was "Add python.exe to PATH" ticked? If not, re-run the installer → **Modify** → enable "Add Python to environment variables".
3. Did they reopen PowerShell after installing? An old window doesn't see PATH changes.

</details>

### 15. Where does `print()` output go in a cloud application? 🟡

<details>
<summary>👀 Show answer</summary>

In cloud services, `print()` output usually becomes the app's **logs**. For example, AWS Lambda sends it to **CloudWatch Logs**, and Google Cloud Run sends it to **Cloud Logging**. So `print()` is often the first debugging tool in the cloud. (Bigger apps use the `logging` module — covered later.)

</details>
