# Lesson 01 — Install Python on Windows & Write Your First Program

🌐 **English** | [हिंदी](README.hi.md)

🎯 **Interview prep:** [Interview questions & answers](interview-questions.md) for this lesson

No coding experience needed. This lesson starts from absolute zero.

## What you'll learn
- What a program is
- How to install Python and a code editor on Windows
- How to write and run your first Python file
- `print()`, comments, variables, f-strings and `type()`

## What is a program?
A program is a list of instructions for the computer, written in a language it understands.
Python is one such language. It reads almost like English, which makes it a great first language.
Python runs your file **from top to bottom, one line at a time**.

---

## Step 1 — Install Python
1. Go to **https://www.python.org/downloads/** and click **Download Python 3.x**.
2. Open the downloaded installer.
3. ⚠️ On the first screen, tick **"Add python.exe to PATH"** (very important).
4. Click **Install Now** and wait until it finishes.

**Alternative (one command):** open **PowerShell** and run:
```powershell
winget install Python.Python.3.13
```

## Step 2 — Check the installation
Close and reopen PowerShell (Start menu → type `PowerShell` → open), then run:
```powershell
python --version
```
You should see something like `Python 3.13.x`.

> If you see *"Python was not found"* or the Microsoft Store opens, try `py --version`.
> If that works, use `py` instead of `python` in every command of this course.

## Step 3 — Install a code editor (VS Code)
1. Download **Visual Studio Code** from **https://code.visualstudio.com/** and install it.
2. Open VS Code → click the **Extensions** icon on the left → search **Python** → install the one by **Microsoft**.

## Step 4 — Install Git and get the code
1. Download **Git for Windows** from **https://git-scm.com/download/win** and install it (default options are fine).
2. In PowerShell:
   ```powershell
   cd $HOME\Documents
   git clone https://github.com/MadhavSake/just-enough-python-for-genai-on-cloud.git
   cd just-enough-python-for-genai-on-cloud
   code .
   ```
   The last command opens the folder in VS Code.

## Step 5 — Run your first program
In VS Code, open `lesson-01-install-python\hello.py`, then open the terminal (**View → Terminal**) and run:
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

## Understand the code line by line

```python
# Lines that start with # are "comments".
```
A line starting with `#` is a **comment**. Python ignores it — it's a note for humans.

```python
print("Hello, World!")
```
`print()` shows output on the screen. Text always goes inside quotes: `"like this"` or `'like this'`.

```python
name = "Alex"
age = 25
```
A **variable** is like a named box that stores a value. `=` means: store the value on the right in the box on the left.

```python
print("Hello,", name)
```
`print()` can show several values separated by commas. Python adds a space between them automatically.

```python
print(f"{name} is {age} years old")
```
**f-string**: put `f` before the quotes and write the variable inside `{ }`. Python puts its value into the text.

```python
print(type(name))   # <class 'str'>
print(type(age))    # <class 'int'>
```
`type()` tells you what kind of value a variable holds. `str` = text (string), `int` = whole number (integer).

---

## ⚠️ Common mistakes

You will see these errors often. Don't worry — read the **last line** of the error, it tells you what went wrong.

### 1. Missing closing bracket
```python
❌ print("Hello"
```
```
SyntaxError: '(' was never closed
```
```python
✅ print("Hello")
```
Every `(` needs a matching `)`.

### 2. Capital letter in `print`
```python
❌ Print("Hi")
```
```
NameError: name 'Print' is not defined. Did you mean: 'print'?
```
```python
✅ print("Hi")
```
Python is case-sensitive. `print` is always lowercase.

### 3. Forgetting quotes around text
```python
❌ print(Hello)
```
```
NameError: name 'Hello' is not defined
```
```python
✅ print("Hello")
```
Without quotes, Python thinks `Hello` is a variable name.

### 4. Extra space at the start of a line
```python
❌     print("Hi")
```
```
IndentationError: unexpected indent
```
```python
✅ print("Hi")
```
Spaces at the start of a line have a meaning in Python. For now, start every line at the left edge.

### 5. Same quote inside the text
```python
❌ print("It"s ok")
```
```
SyntaxError: unterminated string literal (detected at line 1)
```
```python
✅ print("It's ok")
```
Use double quotes outside when the text has a single quote inside (or the other way round).

---

## Key ideas
| Concept | Example | Meaning |
|---|---|---|
| Comment | `# note` | Ignored by Python, notes for humans |
| print | `print("Hi")` | Shows something on the screen |
| String | `"Alex"` | Text, always inside quotes |
| Integer | `25` | Whole number, no quotes |
| Variable | `age = 25` | A named box that stores a value |
| f-string | `f"Age: {age}"` | Puts variables inside text |
| type | `type(age)` | Tells you the kind of value |

---

## 🏋️ Exercises

Create each file inside the `lesson-01-install-python` folder and run it. Try first, then check the solution.

### Exercise 1 — About me 🟢 Easy
Create `ex1_about_me.py` with two variables, `name` and `city`. Using an f-string, print:
```
Alex lives in Paris
```
✅ Solution: [`solutions/ex1_about_me.py`](solutions/ex1_about_me.py)

### Exercise 2 — Profile card 🟢 Easy
Create `ex2_profile_card.py` with `name`, `age` and `city`. Print a small card, then the type of each variable:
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
This code has **3 mistakes**. Copy it into `ex3_fix_the_bugs.py`, run it, read each error, and fix them one by one:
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
