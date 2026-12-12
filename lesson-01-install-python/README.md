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

## Try it yourself
1. Change `name` and `age` to your own values and run the file again.
2. Add a new variable `city` and print: `Alex lives in Paris`.
3. Remove the quotes around `"Alex"` and run it. Read the error message — errors are normal and helpful!
