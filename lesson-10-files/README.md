# Lesson 10 — Working with Files

🌐 **English** | [हिंदी](README.hi.md)

🎯 **Interview prep:** [Interview questions & answers](interview-questions.md) for this lesson

Until now, every value lived inside your code and disappeared when the program ended. Real programs **read** data from files (logs, CSV reports, documents) and **save** results (reports, summaries, chat history). This lesson teaches you how — the first step of Phase 2: connecting Python to the real world.

Each topic has its own file. Run them one by one, in order:

| # | Topic | File |
|---|---|---|
| 1 | Writing files | [`01_writing_files.py`](01_writing_files.py) |
| 2 | Reading files | [`02_reading_files.py`](02_reading_files.py) |
| 3 | File modes: write, append, create | [`03_file_modes.py`](03_file_modes.py) |
| 4 | `pathlib`: paths and folders | [`04_pathlib.py`](04_pathlib.py) |
| 5 | CSV files | [`05_csv_files.py`](05_csv_files.py) |
| 6 | Processing a file line by line | [`06_line_by_line.py`](06_line_by_line.py) |
| 7 | Real-world example | [`07_real_world_example.py`](07_real_world_example.py) |

**Sample data** to practise with is in [`sample_data/`](sample_data/):

| File | What it is |
|---|---|
| `app.log` | 12 lines of application logs (INFO / WARNING / ERROR) |
| `servers.csv` | a server inventory table |
| `docs/*.txt` | 3 short documents (Kubernetes, Python, RAG) |

Files your scripts create go into an `output/` folder next to the scripts (it's ignored by git, so it never gets committed).

```powershell
python lesson-10-files\01_writing_files.py
```

---

## 1. Writing files

▶️ Code: [`01_writing_files.py`](01_writing_files.py) · Run: `python lesson-10-files\01_writing_files.py`

```python
with open(OUTPUT / "hello.txt", "w", encoding="utf-8") as f:
    f.write("Hello from Python!\n")
    f.write("This is line 2.\n")
```

| Part | Meaning |
|---|---|
| `open(path, "w")` | open a file for **writing** (`"w"` creates it, or **empties** it if it exists) |
| `encoding="utf-8"` | store text in the universal UTF-8 format (works with every language and emoji) |
| `with ... as f:` | `f` is the open file; it's **closed automatically** when the block ends |
| `f.write(text)` | writes text — it does **not** add a new line, so add `\n` yourself |

💡 **Always use `with`.** If a file isn't closed, the text may never actually reach the disk (see Common mistake 5).

`write()` only accepts **text**, so turn numbers into text with an f-string: `f.write(f"cpu={cpu}\n")`.

**About the first lines of the file:**
```python
from pathlib import Path
OUTPUT = Path(__file__).parent / "output"
OUTPUT.mkdir(exist_ok=True)
```
This means *"the `output` folder next to this script — create it if it doesn't exist"*. It makes the script work **no matter which folder you run it from**. You'll understand it fully in Section 4.

### 🌍 Where is this used in real projects?
- **Cloud:** save a cost report, an inventory list or a deployment log
- **GenAI:** save the AI's answer to a file, or save a generated document

---

## 2. Reading files

▶️ Code: [`02_reading_files.py`](02_reading_files.py) · Run: `python lesson-10-files\02_reading_files.py`

Three ways to read:

| Way | Gives you | Best for |
|---|---|---|
| `f.read()` | the whole file as **one string** | small files |
| `for line in f:` | **one line at a time** | big files (uses very little memory) |
| `f.readlines()` | a **list** of lines (each still ends with `\n`) | when you need all lines as a list |

```python
with open(DOCS / "python.txt", encoding="utf-8") as f:   # "r" (read) is the default
    for number, line in enumerate(f, start=1):
        print(f"{number}: {line.strip()}")
```

⚠️ Each line you read **ends with `\n`**. Use `.strip()` to remove it, otherwise `print` shows an extra empty line.

A clean list of lines without `\n`, in one line:
```python
lines = path.read_text(encoding="utf-8").splitlines()
```

### 🌍 Where is this used in real projects?
- **Cloud:** read a config file, a list of server names, or a log file to look for errors
- **GenAI:** read documents to send to an AI model, or a prompt template stored in a file

---

## 3. File modes: write, append, create

▶️ Code: [`03_file_modes.py`](03_file_modes.py) · Run: `python lesson-10-files\03_file_modes.py`

| Mode | Name | If the file exists | If it doesn't exist |
|---|---|---|---|
| `"r"` | read (default) | reads it | ❌ `FileNotFoundError` |
| `"w"` | write | ⚠️ **empties it** first | creates it |
| `"a"` | append | adds to the **end** | creates it |
| `"x"` | exclusive create | ❌ `FileExistsError` | creates it |

```python
with open(log_file, "w", encoding="utf-8") as f:   # fresh file
    f.write("deploy started\n")
with open(log_file, "a", encoding="utf-8") as f:   # add to the end
    f.write("deploy finished\n")
```

`f.writelines(list_of_strings)` writes a whole list — but like `write()`, it doesn't add `\n` for you.

💡 Use `"a"` for logs and history that should **grow**. Use `"x"` (or check `.exists()` first) for files that must **never be overwritten**.

### 🌍 Where is this used in real projects?
- **Cloud:** append a line to an audit log every time your script changes something
- **GenAI:** append every question and answer to a chat history file, so nothing is lost

---

## 4. `pathlib`: paths and folders

▶️ Code: [`04_pathlib.py`](04_pathlib.py) · Run: `python lesson-10-files\04_pathlib.py`

`pathlib.Path` is the modern way to work with file paths. Join parts with `/` — it works the same on **Windows, Mac and Linux**, so no backslash problems (Lesson 03):

```python
from pathlib import Path
HERE = Path(__file__).parent              # the folder this script is in
log_path = HERE / "sample_data" / "app.log"
```

| Code | Result for `.../sample_data/app.log` |
|---|---|
| `log_path.name` | `app.log` |
| `log_path.stem` | `app` |
| `log_path.suffix` | `.log` |
| `log_path.parent` | the `sample_data` folder |
| `log_path.exists()` | `True` |
| `log_path.is_file()` | `True` |

| Task | Code |
|---|---|
| Create a folder (and missing parents) | `folder.mkdir(parents=True, exist_ok=True)` |
| Quick write / read | `path.write_text("hi", encoding="utf-8")`, `path.read_text(encoding="utf-8")` |
| Files in a folder | `folder.glob("*.txt")` (`*` = anything) |
| Files in all sub-folders | `folder.rglob("*.txt")` |
| File size in bytes | `path.stat().st_size` |

**`Path(__file__).parent` vs `Path.cwd()`:**
- `Path.cwd()` is the folder you **ran Python from** — it changes depending on where your terminal is
- `Path(__file__).parent` is the folder **the script is in** — it never changes

Building paths from `Path(__file__).parent` means your script finds its files even if someone runs it from another folder.

### 🌍 Where is this used in real projects?
- **Cloud:** find every `.log` file in a folder; create `reports/2026/12/` folders for daily reports
- **GenAI:** load **every** document in a folder for RAG: `for doc in docs_folder.glob("*.txt"):`

---

## 5. CSV files

▶️ Code: [`05_csv_files.py`](05_csv_files.py) · Run: `python lesson-10-files\05_csv_files.py`

A **CSV** (comma-separated values) file is a simple table: the first line has the column names, and each next line is a row. Excel and Google Sheets can open and save CSV files.

```
name,region,env,cpu_percent,cost_per_hour
web-1,ap-south-1,prod,45.0,0.096
```

Python's built-in `csv` module reads and writes them:

**Read** — `csv.DictReader` turns each row into a dict, using the header as keys:
```python
import csv
with open("servers.csv", newline="", encoding="utf-8") as f:
    servers = list(csv.DictReader(f))
servers[0]["name"]      # 'web-1'
```

⚠️ **Every value from a CSV is text** — even numbers. Convert with `float()` or `int()` before doing math.

**Write** — `csv.DictWriter` writes dicts as rows:
```python
with open("monthly_costs.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["name", "env", "monthly_cost"])
    writer.writeheader()
    writer.writerows(report)
```

There's also `csv.reader` / `csv.writer`, which work with **lists** instead of dicts.

⚠️ Always open CSV files with `newline=""`. Without it, Windows adds an empty line between every row.

### 🌍 Where is this used in real projects?
- **Cloud:** cloud billing exports and inventory reports are usually CSV files — read them, analyse them, write a summary CSV for your manager
- **GenAI:** a CSV of questions to test an AI app with, or a CSV of document chunks (Exercise 5)

---

## 6. Processing a file line by line

▶️ Code: [`06_line_by_line.py`](06_line_by_line.py) · Run: `python lesson-10-files\06_line_by_line.py`

`for line in f:` reads **one line at a time**, so it uses very little memory — it works the same on a 1 KB file or a 10 GB log. Combine it with what you already know (Lessons 03, 05, 06, 07):

```python
with open(LOG, encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue                         # skip empty lines
        parts = line.split(" ", 4)           # date, time, level, service, message
        level = parts[2]
        level_counts[level] = level_counts.get(level, 0) + 1
```

Output:
```
Lines read: 12
By level: {'INFO': 6, 'WARNING': 2, 'ERROR': 4}
Errors by service: {'payments-api': 2, 'auth-service': 2}
Summary written to log_summary.txt
```

### 🌍 Where is this used in real projects?
- **Cloud:** scan huge server logs for errors without running out of memory; count requests per status code
- **GenAI:** go through a large file of user questions and send them to the AI one by one (or in batches)

---

## 7. Real-world example: everything together

▶️ Code: [`07_real_world_example.py`](07_real_world_example.py) · Run: `python lesson-10-files\07_real_world_example.py`

| Task | Tools used |
|---|---|
| Copy only the ERROR lines from a log into a new file | two files open at once, `for line in f` |
| Turn a server CSV into a health report CSV | `csv.DictReader`, `csv.writer` |
| Load every document in a folder (first step of RAG) | `glob("*.txt")`, `read_text()`, a dict |
| Find relevant documents and save a prompt to a file | list comprehension, `in`, `write_text()` |
| Save a chat transcript | append mode `"a"` |

Output:
```
Saved 4 error lines to errors_only.log
Saved health_report.csv
Loaded kubernetes   50 words
Loaded python       30 words
Loaded rag          51 words
1 relevant document(s); prompt saved to prompt.txt (346 characters)
Chat appended to chat_transcript.txt
```

💡 **Two files in one `with`:** `with open(a) as src, open(b, "w") as dst:` opens both and closes both. A `\` at the end of a line lets a long line continue on the next one.

💡 Run the script twice and open `output/chat_transcript.txt` — the chat appears **twice**, because append mode never deletes old content.

---

## ⚠️ Common mistakes

### 1. The file doesn't exist (or the path is wrong)
```python
❌ open("missing.txt")
```
```
FileNotFoundError: [Errno 2] No such file or directory: 'missing.txt'
```
✅ Check the spelling and folder. Build paths from `Path(__file__).parent`, and check with `path.exists()` before reading.

### 2. Writing a number instead of text
```python
❌ f.write(42)
```
```
TypeError: write() argument must be str, not int
```
```python
✅ f.write(f"{42}\n")
```

### 3. Reading from a file opened for writing
```python
❌ with open("a.txt", "w") as f:
    f.read()
```
```
io.UnsupportedOperation: not readable
```
✅ Open with `"r"` to read and `"w"` / `"a"` to write.

### 4. Writing into a folder that doesn't exist
```python
❌ Path("x/y/z.txt").write_text("hi")
```
```
FileNotFoundError: [Errno 2] No such file or directory: 'x/y/z.txt'
```
```python
✅ path = Path("x/y/z.txt")
path.parent.mkdir(parents=True, exist_ok=True)
path.write_text("hi")
```

### 5. Not closing the file 🔴 (no error, the data isn't saved!)
```python
❌ f = open("b.txt", "w")
f.write("x")
print(open("b.txt").read() == "")    # True — the file is still empty!
```
```python
✅ with open("b.txt", "w") as f:
    f.write("x")
```
Python keeps written text in memory and saves it to disk when the file is closed. `with` closes it for you, even if an error happens.

### 6. `"w"` instead of `"a"` 🔴 (no error, old data deleted!)
```python
❌ with open("history.log", "w") as f:     # every run wipes the history
```
```python
✅ with open("history.log", "a") as f:
```

### 7. Forgetting that lines end with `\n` 🔴 (no error, wrong results!)
```python
❌ for line in f:
    if line == "web-1":        # never True: the line is "web-1\n"
```
```python
✅ for line in f:
    if line.strip() == "web-1":
```

### 8. Doing math on CSV values 🔴 (wrong result or error!)
```python
❌ total += row["cost"]          # row["cost"] is text like "0.096"
```
```python
✅ total += float(row["cost"])
```

### 9. Creating a folder where a file already exists
```python
❌ Path("a.txt").mkdir()
```
```
FileExistsError: [Errno 17] File exists: 'a.txt'
```
✅ Use `mkdir(exist_ok=True)` for folders, and don't give a folder the same name as a file.

---

## Quick recap

| Concept | Example |
|---|---|
| Write | `with open(p, "w", encoding="utf-8") as f: f.write("text\n")` |
| Append | `open(p, "a", encoding="utf-8")` |
| Read all | `f.read()`, `p.read_text(encoding="utf-8")` |
| Read line by line | `for line in f: line.strip()` |
| List of clean lines | `p.read_text().splitlines()` |
| Path of this script's folder | `Path(__file__).parent` |
| Join paths | `HERE / "data" / "app.log"` |
| Name parts | `.name`, `.stem`, `.suffix`, `.parent` |
| Exists? | `p.exists()` |
| Create folders | `p.mkdir(parents=True, exist_ok=True)` |
| Find files | `folder.glob("*.txt")`, `folder.rglob("*.txt")` |
| Read CSV | `list(csv.DictReader(f))` — values are text! |
| Write CSV | `csv.DictWriter(f, fieldnames=[...])`, `newline=""` |

---

## 🏋️ Exercises

Create each file inside the `lesson-10-files` folder and run it. Try first, then check the solution.

💡 The solutions live in `solutions/`, one folder deeper, so they use `Path(__file__).parent.parent` to reach the lesson folder. Your own files, placed directly in `lesson-10-files`, can use `Path(__file__).parent`.

### Exercise 1 — Write and read notes 🟢 Easy
Create `ex1_write_notes.py`. Write these 3 notes to `output/notes.txt`, one per line, then read the file back and print each line with a number:
```
1. Learn file handling
2. Practice with CSV
3. Build the log analyzer
```
✅ Solution: [`solutions/ex1_write_notes.py`](solutions/ex1_write_notes.py)

### Exercise 2 — Text statistics 🟢 Easy
Create `ex2_text_stats.py`. Read `sample_data/docs/rag.txt` and print:
```
File       : rag.txt
Lines      : 5
Words      : 51
Characters : 300
Longest line: Those chunks are added to the prompt, so the AI answers from your own data.
```
✅ Solution: [`solutions/ex2_text_stats.py`](solutions/ex2_text_stats.py)

### Exercise 3 — Error extractor 🟡 Medium
Create `ex3_error_extractor.py`. Read `sample_data/app.log`, save only the ERROR lines to `output/errors.log`, and print a short table (time, service, message):
```
Found 4 errors, saved to errors.log
  10:02:30  payments-api  Database timeout after 30 s
  10:05:44  auth-service  Invalid token for user 1042
  10:09:15  payments-api  Disk usage at 95%
  10:12:47  auth-service  Database timeout after 30 s
```
✅ Solution: [`solutions/ex3_error_extractor.py`](solutions/ex3_error_extractor.py)

### Exercise 4 — CSV cost report 🟡 Medium
Create `ex4_csv_cost_report.py`. Read `sample_data/servers.csv`, add a `monthly_cost` column (`cost_per_hour × 730`, rounded to 2 decimals), save all columns to `output/cost_report.csv`, and print:
```
Servers        : 5
Total monthly  : $325.87
Most expensive : db-1 ($140.16)
Saved          : cost_report.csv
```
✅ Solution: [`solutions/ex4_csv_cost_report.py`](solutions/ex4_csv_cost_report.py)

### Exercise 5 — Document chunker that saves to CSV 🔴 Hard
Create `ex5_doc_chunker.py`. For **every** `.txt` file in `sample_data/docs/`:
1. Split the text into chunks of **20 words** (no word cut in half)
2. Give each chunk an id like `rag-1`, `rag-2`...
3. Save all chunks to `output/chunks.csv` with the columns `doc`, `chunk_id`, `word_count`, `text`

Print:
```
kubernetes.txt   -> 3 chunks
python.txt       -> 2 chunks
rag.txt          -> 3 chunks
Total chunks: 8 -> saved to chunks.csv
First chunk : Kubernetes is a system for running containers across many se...
```
💡 Hint: `words = text.split()`, then `" ".join(words[i:i + 20])` for `i` in `range(0, len(words), 20)`. Splitting by **words** is better than by characters (Lesson 06), because no word is cut in half.

✅ Solution: [`solutions/ex5_doc_chunker.py`](solutions/ex5_doc_chunker.py)

---

➡️ **Next:** Lesson 11 — JSON & YAML: the formats of cloud configs and AI APIs
