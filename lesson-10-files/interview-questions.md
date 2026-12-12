# Lesson 10 — Interview Questions & Answers

🌐 **English** | [हिंदी](interview-questions.hi.md) · ⬅️ [Back to lesson](README.md)

Levels: 🟢 Basic · 🟡 Intermediate · 🔴 Tricky

---

### 1. How do you open and read a file in Python? 🟢

<details>
<summary>👀 Show answer</summary>

```python
with open("notes.txt", "r", encoding="utf-8") as f:
    text = f.read()
```
`"r"` (read) is the default mode, so `open("notes.txt", encoding="utf-8")` does the same.

</details>

---

### 2. Why should you use `with` when working with files? 🟢

<details>
<summary>👀 Show answer</summary>

`with` is a **context manager**: it closes the file automatically when the block ends — even if an error happens inside. Unclosed files can lose data that was written but not yet saved to disk, and keep the file locked on Windows.

</details>

---

### 3. What are the main file modes? 🟢

<details>
<summary>👀 Show answer</summary>

| Mode | Meaning |
|---|---|
| `"r"` | read (error if missing) |
| `"w"` | write (creates, or **empties** an existing file) |
| `"a"` | append (adds to the end) |
| `"x"` | create only (error if it exists) |
| `"b"` | binary, combined with others: `"rb"`, `"wb"` (images, PDFs) |
| `"+"` | read and write: `"r+"` |

</details>

---

### 4. What is the difference between `read()`, `readline()` and `readlines()`? 🟡

<details>
<summary>👀 Show answer</summary>

- `read()` — the whole file as one string
- `readline()` — the **next single line**
- `readlines()` — a list of all lines (each ending with `\n`)

For large files, loop over the file object (`for line in f:`) — it reads one line at a time.

</details>

---

### 5. How do you read a very large file (e.g. 10 GB) without running out of memory? 🟡

<details>
<summary>👀 Show answer</summary>

Loop over it line by line:
```python
with open("huge.log", encoding="utf-8") as f:
    for line in f:
        process(line)
```
Only one line is in memory at a time. Avoid `read()` and `readlines()`, which load everything.

</details>

---

### 6. Why do lines read from a file end with `\n`? How do you remove it? 🟢

<details>
<summary>👀 Show answer</summary>

The newline character is part of the file's content. Remove it with `line.strip()` (or `line.rstrip("\n")` to remove only the newline). `text.splitlines()` gives lines without `\n`.

</details>

---

### 7. What does `encoding="utf-8"` do, and why specify it? 🟡

<details>
<summary>👀 Show answer</summary>

It tells Python how to turn bytes on disk into text. If you don't specify it, Python uses the operating system's default, which on Windows can be a different encoding — so a file with non-English characters (Hindi, emoji, `°`) may fail with a `UnicodeDecodeError` or show garbled text. Always specify `utf-8` for portable code.

</details>

---

### 8. What is `pathlib`? Why is it better than string paths? 🟡

<details>
<summary>👀 Show answer</summary>

`pathlib.Path` represents file paths as objects:
- Join with `/`: `Path("data") / "app.log"` — works on Windows, Mac and Linux
- Easy parts: `.name`, `.stem`, `.suffix`, `.parent`
- Useful methods: `.exists()`, `.mkdir()`, `.glob()`, `.read_text()`, `.write_text()`

String paths need manual separators and are prone to backslash bugs on Windows.

</details>

---

### 9. What is the difference between `Path.cwd()` and `Path(__file__).parent`? 🔴

<details>
<summary>👀 Show answer</summary>

- `Path.cwd()` — the folder the program was **started from** (changes with your terminal location)
- `Path(__file__).parent` — the folder **containing the script** (always the same)

Use `Path(__file__).parent` to find files that ship with your script, so it works no matter where it's run from.

</details>

---

### 10. How do you check if a file exists before opening it? 🟢

<details>
<summary>👀 Show answer</summary>

```python
from pathlib import Path
if Path("config.json").exists():
    ...
```
(You'll also learn to handle `FileNotFoundError` with `try` / `except` in Lesson 12.)

</details>

---

### 11. How do you list all `.log` files in a folder, including sub-folders? 🟢

<details>
<summary>👀 Show answer</summary>

```python
Path("logs").glob("*.log")     # this folder only
Path("logs").rglob("*.log")    # this folder and all sub-folders
```

</details>

---

### 12. How do you create nested folders in one step? 🟢

<details>
<summary>👀 Show answer</summary>

```python
Path("reports/2026/12").mkdir(parents=True, exist_ok=True)
```
`parents=True` creates missing parent folders; `exist_ok=True` avoids an error if the folder already exists.

</details>

---

### 13. What is a CSV file? How do you read one into a list of dicts? 🟢

<details>
<summary>👀 Show answer</summary>

A plain-text table: the first line holds column names and each line is a row, separated by commas.
```python
import csv
with open("servers.csv", newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
```

</details>

---

### 14. Why not just use `line.split(",")` to read a CSV? 🔴

<details>
<summary>👀 Show answer</summary>

Because CSV values can contain commas inside quotes, e.g. `"Mumbai, India",42`. `split(",")` would break it into wrong columns. The `csv` module handles quoting, escaping and different line endings correctly.

</details>

---

### 15. Why open CSV files with `newline=""`? 🟡

<details>
<summary>👀 Show answer</summary>

The `csv` module handles line endings itself. Without `newline=""`, Python also translates them, and on Windows this produces an empty line between every row when writing.

</details>

---

### 16. What type are the values you read from a CSV file? 🟢

<details>
<summary>👀 Show answer</summary>

Always **strings**. Convert numbers with `int()` / `float()` before calculations.

</details>

---

### 17. How would you write a list of dicts to a CSV file? 🟢

<details>
<summary>👀 Show answer</summary>

```python
with open("out.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["name", "cost"])
    writer.writeheader()
    writer.writerows(rows)
```

</details>

---

### 18. What is the difference between text mode and binary mode? 🔴

<details>
<summary>👀 Show answer</summary>

- **Text mode** (`"r"`, `"w"`): you read/write `str`; Python handles encoding and line endings
- **Binary mode** (`"rb"`, `"wb"`): you read/write raw `bytes`; nothing is changed

Use binary mode for non-text files: images, PDFs, ZIP files, or when uploading files to cloud storage.

</details>

---

## 🌍 Real-world scenario questions

### 19. Your script works when you run it from its own folder but fails with `FileNotFoundError` when run from elsewhere. Why? 🟡

<details>
<summary>👀 Show answer</summary>

It uses a **relative path** like `"data/app.log"`, which is resolved from the current working folder. Build the path from the script's location instead:
```python
DATA = Path(__file__).parent / "data" / "app.log"
```

</details>

### 20. How would you extract all ERROR lines from a big log file into a new file? 🟡

<details>
<summary>👀 Show answer</summary>

```python
with open("app.log", encoding="utf-8") as src, open("errors.log", "w", encoding="utf-8") as dst:
    for line in src:
        if " ERROR " in line:
            dst.write(line)
```
Line by line, so it works for files of any size.

</details>

### 21. Your chat history file only ever contains the last conversation. What's wrong? 🟢

<details>
<summary>👀 Show answer</summary>

It's opened with `"w"`, which empties the file each time. Use `"a"` (append) to keep adding to the end.

</details>

### 22. How would you prepare a folder of documents for a RAG system? 🔴

<details>
<summary>👀 Show answer</summary>

1. Find every file: `for path in docs.glob("*.txt"):`
2. Read each one: `path.read_text(encoding="utf-8")`
3. Split it into chunks (by words or sentences, ideally with overlap)
4. Save the chunks with metadata (source document, chunk id) — e.g. to a CSV or JSON file — so they can later be turned into embeddings and searched

</details>
