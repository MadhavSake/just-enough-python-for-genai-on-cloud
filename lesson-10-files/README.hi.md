# Lesson 10 — Files के साथ काम करना

🌐 [English](README.md) | **हिंदी**

🎯 **Interview prep:** इस lesson के [Interview questions और answers](interview-questions.hi.md)

अब तक हर value आपके code के अंदर रहती थी और program end होते ही गायब हो जाती थी। Real programs files से data **read** करते हैं (logs, CSV reports, documents) और results **save** करते हैं (reports, summaries, chat history)। इस lesson में आप यही सीखेंगे। यह Phase 2 का पहला step है: Python को real world से connect करना।

हर topic की अपनी अलग file है। इन्हें order में एक-एक करके run करें:

| # | Topic | File |
|---|---|---|
| 1 | Files लिखना | [`01_writing_files.py`](01_writing_files.py) |
| 2 | Files पढ़ना | [`02_reading_files.py`](02_reading_files.py) |
| 3 | File modes: write, append, create | [`03_file_modes.py`](03_file_modes.py) |
| 4 | `pathlib`: paths और folders | [`04_pathlib.py`](04_pathlib.py) |
| 5 | CSV files | [`05_csv_files.py`](05_csv_files.py) |
| 6 | File को line by line process करना | [`06_line_by_line.py`](06_line_by_line.py) |
| 7 | Real-world example | [`07_real_world_example.py`](07_real_world_example.py) |

Practice के लिए **sample data** [`sample_data/`](sample_data/) में है:

| File | यह क्या है |
|---|---|
| `app.log` | application logs की 12 lines (INFO / WARNING / ERROR) |
| `servers.csv` | server inventory की table |
| `docs/*.txt` | 3 छोटे documents (Kubernetes, Python, RAG) |

आपकी scripts जो files बनाती हैं, वे scripts के बगल में `output/` folder में जाती हैं (git इसे ignore करता है, इसलिए यह कभी commit नहीं होता)।

```powershell
python lesson-10-files\01_writing_files.py
```

---

## 1. Files लिखना

▶️ Code: [`01_writing_files.py`](01_writing_files.py) · Run: `python lesson-10-files\01_writing_files.py`

```python
with open(OUTPUT / "hello.txt", "w", encoding="utf-8") as f:
    f.write("Hello from Python!\n")
    f.write("This is line 2.\n")
```

| Part | Meaning |
|---|---|
| `open(path, "w")` | file को **writing** के लिए open करो (`"w"` file बनाता है, या पहले से हो तो उसे **empty** कर देता है) |
| `encoding="utf-8"` | text को universal UTF-8 format में store करो (हर language और emoji के साथ काम करता है) |
| `with ... as f:` | `f` open file है; block end होने पर यह **अपने आप close** हो जाती है |
| `f.write(text)` | text लिखता है। यह new line add **नहीं** करता, इसलिए `\n` खुद लगाएँ |

💡 **हमेशा `with` use करें।** File close न हो तो text शायद कभी disk तक पहुँचे ही नहीं (Common mistake 5 देखें)।

`write()` सिर्फ़ **text** accept करता है, इसलिए numbers को f-string से text में बदलें: `f.write(f"cpu={cpu}\n")`।

**File की पहली lines के बारे में:**
```python
from pathlib import Path
OUTPUT = Path(__file__).parent / "output"
OUTPUT.mkdir(exist_ok=True)
```
इसका मतलब है *"इस script के बगल वाला `output` folder, न हो तो बना दो"*। इससे script **किसी भी folder से run करने पर** काम करती है। Section 4 में आप इसे पूरी तरह समझेंगे।

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** cost report, inventory list या deployment log save करना
- **GenAI:** AI का answer file में save करना, या generate हुआ document save करना

---

## 2. Files पढ़ना

▶️ Code: [`02_reading_files.py`](02_reading_files.py) · Run: `python lesson-10-files\02_reading_files.py`

पढ़ने के तीन तरीके:

| तरीका | क्या देता है | किसके लिए best |
|---|---|---|
| `f.read()` | पूरी file **एक string** की तरह | छोटी files |
| `for line in f:` | **एक बार में एक line** | बड़ी files (बहुत कम memory use करता है) |
| `f.readlines()` | lines की **list** (हर line अभी भी `\n` पर end होती है) | जब सारी lines list की तरह चाहिए |

```python
with open(DOCS / "python.txt", encoding="utf-8") as f:   # "r" (read) default है
    for number, line in enumerate(f, start=1):
        print(f"{number}: {line.strip()}")
```

⚠️ पढ़ी गई हर line **`\n` पर end होती है**। इसे हटाने के लिए `.strip()` use करें, वरना `print` एक extra empty line दिखाता है।

एक line में `\n` के बिना lines की clean list:
```python
lines = path.read_text(encoding="utf-8").splitlines()
```

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** config file, server names की list, या errors ढूँढने के लिए log file पढ़ना
- **GenAI:** AI model को भेजने के लिए documents पढ़ना, या file में stored prompt template पढ़ना

---

## 3. File modes: write, append, create

▶️ Code: [`03_file_modes.py`](03_file_modes.py) · Run: `python lesson-10-files\03_file_modes.py`

| Mode | Name | File पहले से है तो | File नहीं है तो |
|---|---|---|---|
| `"r"` | read (default) | उसे पढ़ता है | ❌ `FileNotFoundError` |
| `"w"` | write | ⚠️ पहले **उसे empty करता है** | उसे बनाता है |
| `"a"` | append | **end** में add करता है | उसे बनाता है |
| `"x"` | exclusive create | ❌ `FileExistsError` | उसे बनाता है |

```python
with open(log_file, "w", encoding="utf-8") as f:   # fresh file
    f.write("deploy started\n")
with open(log_file, "a", encoding="utf-8") as f:   # end में add करो
    f.write("deploy finished\n")
```

`f.writelines(list_of_strings)` पूरी list लिखता है, लेकिन `write()` की तरह यह भी `\n` add नहीं करता।

💡 जो logs और history **बढ़ती** रहनी चाहिए, उनके लिए `"a"` use करें। जो files **कभी overwrite नहीं** होनी चाहिए, उनके लिए `"x"` use करें (या पहले `.exists()` check करें)।

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** आपकी script जब भी कुछ change करे, audit log में एक line append करना
- **GenAI:** हर question और answer को chat history file में append करना, ताकि कुछ भी न खोए

---

## 4. `pathlib`: paths और folders

▶️ Code: [`04_pathlib.py`](04_pathlib.py) · Run: `python lesson-10-files\04_pathlib.py`

`pathlib.Path` file paths के साथ काम करने का modern तरीका है। Parts को `/` से जोड़ें। यह **Windows, Mac और Linux** पर same काम करता है, इसलिए backslash की problems नहीं होतीं (Lesson 03):

```python
from pathlib import Path
HERE = Path(__file__).parent              # वह folder जिसमें यह script है
log_path = HERE / "sample_data" / "app.log"
```

| Code | `.../sample_data/app.log` के लिए result |
|---|---|
| `log_path.name` | `app.log` |
| `log_path.stem` | `app` |
| `log_path.suffix` | `.log` |
| `log_path.parent` | `sample_data` folder |
| `log_path.exists()` | `True` |
| `log_path.is_file()` | `True` |

| Task | Code |
|---|---|
| Folder बनाना (और missing parents भी) | `folder.mkdir(parents=True, exist_ok=True)` |
| Quick write / read | `path.write_text("hi", encoding="utf-8")`, `path.read_text(encoding="utf-8")` |
| Folder की files | `folder.glob("*.txt")` (`*` = कुछ भी) |
| सारे sub-folders की files | `folder.rglob("*.txt")` |
| File का size bytes में | `path.stat().st_size` |

**`Path(__file__).parent` vs `Path.cwd()`:**
- `Path.cwd()` वह folder है **जहाँ से आपने Python run किया**। यह इस पर depend करता है कि आपका terminal कहाँ है
- `Path(__file__).parent` वह folder है **जिसमें script है**। यह कभी नहीं बदलता

`Path(__file__).parent` से paths बनाने का मतलब है कि कोई script को दूसरे folder से run करे, तब भी script अपनी files ढूँढ लेगी।

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** किसी folder की हर `.log` file ढूँढना; daily reports के लिए `reports/2026/12/` folders बनाना
- **GenAI:** RAG के लिए folder का **हर** document load करना: `for doc in docs_folder.glob("*.txt"):`

---

## 5. CSV files

▶️ Code: [`05_csv_files.py`](05_csv_files.py) · Run: `python lesson-10-files\05_csv_files.py`

**CSV** (comma-separated values) file एक simple table है: पहली line में column names होते हैं, और उसके बाद हर line एक row है। Excel और Google Sheets CSV files open और save कर सकते हैं।

```
name,region,env,cpu_percent,cost_per_hour
web-1,ap-south-1,prod,45.0,0.096
```

Python का built-in `csv` module इन्हें read और write करता है:

**Read**: `csv.DictReader` header को keys की तरह use करके हर row को dict बना देता है:
```python
import csv
with open("servers.csv", newline="", encoding="utf-8") as f:
    servers = list(csv.DictReader(f))
servers[0]["name"]      # 'web-1'
```

⚠️ **CSV की हर value text होती है**, numbers भी। Math करने से पहले `float()` या `int()` से convert करें।

**Write**: `csv.DictWriter` dicts को rows की तरह लिखता है:
```python
with open("monthly_costs.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["name", "env", "monthly_cost"])
    writer.writeheader()
    writer.writerows(report)
```

`csv.reader` / `csv.writer` भी हैं, जो dicts की जगह **lists** के साथ काम करते हैं।

⚠️ CSV files हमेशा `newline=""` के साथ open करें। इसके बिना Windows हर row के बीच एक empty line add कर देता है।

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** cloud billing exports और inventory reports आम तौर पर CSV files होती हैं। इन्हें पढ़ें, analyse करें, और अपने manager के लिए summary CSV लिखें
- **GenAI:** AI app को test करने के लिए questions की CSV, या document chunks की CSV (Exercise 5)

---

## 6. File को line by line process करना

▶️ Code: [`06_line_by_line.py`](06_line_by_line.py) · Run: `python lesson-10-files\06_line_by_line.py`

`for line in f:` **एक बार में एक line** पढ़ता है, इसलिए बहुत कम memory use करता है। यह 1 KB file और 10 GB log पर same तरीके से काम करता है। इसे उन चीज़ों के साथ combine करें जो आप पहले से जानते हैं (Lessons 03, 05, 06, 07):

```python
with open(LOG, encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue                         # empty lines skip करो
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

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** memory खत्म हुए बिना बड़े server logs में errors scan करना; हर status code की requests count करना
- **GenAI:** user questions की एक बड़ी file से questions एक-एक करके (या batches में) AI को भेजना

---

## 7. Real-world example: सब कुछ एक साथ

▶️ Code: [`07_real_world_example.py`](07_real_world_example.py) · Run: `python lesson-10-files\07_real_world_example.py`

| Task | Use हुए tools |
|---|---|
| Log से सिर्फ़ ERROR lines को एक new file में copy करना | एक साथ दो files open, `for line in f` |
| Server CSV को health report CSV में बदलना | `csv.DictReader`, `csv.writer` |
| Folder का हर document load करना (RAG का पहला step) | `glob("*.txt")`, `read_text()`, एक dict |
| Relevant documents ढूँढकर prompt को file में save करना | list comprehension, `in`, `write_text()` |
| Chat transcript save करना | append mode `"a"` |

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

💡 **एक `with` में दो files:** `with open(a) as src, open(b, "w") as dst:` दोनों को open करता है और दोनों को close करता है। Line के end में `\` लगाने से लंबी line अगली line पर continue हो सकती है।

💡 Script को दो बार run करें और `output/chat_transcript.txt` open करें। Chat **दो बार** दिखेगी, क्योंकि append mode पुराना content कभी delete नहीं करता।

---

## ⚠️ Common mistakes

### 1. File exist नहीं करती (या path गलत है)
```python
❌ open("missing.txt")
```
```
FileNotFoundError: [Errno 2] No such file or directory: 'missing.txt'
```
✅ Spelling और folder check करें। `Path(__file__).parent` से paths बनाएँ, और पढ़ने से पहले `path.exists()` से check करें।

### 2. Text की जगह number लिखना
```python
❌ f.write(42)
```
```
TypeError: write() argument must be str, not int
```
```python
✅ f.write(f"{42}\n")
```

### 3. Writing के लिए open की गई file से पढ़ना
```python
❌ with open("a.txt", "w") as f:
    f.read()
```
```
io.UnsupportedOperation: not readable
```
✅ पढ़ने के लिए `"r"` और लिखने के लिए `"w"` / `"a"` से open करें।

### 4. ऐसे folder में लिखना जो exist नहीं करता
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

### 5. File close न करना 🔴 (कोई error नहीं, data save नहीं हुआ!)
```python
❌ f = open("b.txt", "w")
f.write("x")
print(open("b.txt").read() == "")    # True, file अभी भी empty है!
```
```python
✅ with open("b.txt", "w") as f:
    f.write("x")
```
Python लिखा हुआ text memory में रखता है और file close होने पर disk पर save करता है। `with` आपके लिए file close कर देता है, error आने पर भी।

### 6. `"a"` की जगह `"w"` 🔴 (कोई error नहीं, पुराना data delete!)
```python
❌ with open("history.log", "w") as f:     # हर run history मिटा देता है
```
```python
✅ with open("history.log", "a") as f:
```

### 7. भूल जाना कि lines `\n` पर end होती हैं 🔴 (कोई error नहीं, गलत results!)
```python
❌ for line in f:
    if line == "web-1":        # कभी True नहीं होगा: line "web-1\n" है
```
```python
✅ for line in f:
    if line.strip() == "web-1":
```

### 8. CSV values पर math करना 🔴 (गलत result या error!)
```python
❌ total += row["cost"]          # row["cost"] "0.096" जैसा text है
```
```python
✅ total += float(row["cost"])
```

### 9. जहाँ file पहले से है वहाँ folder बनाना
```python
❌ Path("a.txt").mkdir()
```
```
FileExistsError: [Errno 17] File exists: 'a.txt'
```
✅ Folders के लिए `mkdir(exist_ok=True)` use करें, और folder का name किसी file जैसा न रखें।

---

## Quick recap

| Concept | Example |
|---|---|
| Write | `with open(p, "w", encoding="utf-8") as f: f.write("text\n")` |
| Append | `open(p, "a", encoding="utf-8")` |
| सब पढ़ना | `f.read()`, `p.read_text(encoding="utf-8")` |
| Line by line पढ़ना | `for line in f: line.strip()` |
| Clean lines की list | `p.read_text().splitlines()` |
| इस script के folder का path | `Path(__file__).parent` |
| Paths जोड़ना | `HERE / "data" / "app.log"` |
| Name के parts | `.name`, `.stem`, `.suffix`, `.parent` |
| Exist करता है? | `p.exists()` |
| Folders बनाना | `p.mkdir(parents=True, exist_ok=True)` |
| Files ढूँढना | `folder.glob("*.txt")`, `folder.rglob("*.txt")` |
| CSV पढ़ना | `list(csv.DictReader(f))`, values text होती हैं! |
| CSV लिखना | `csv.DictWriter(f, fieldnames=[...])`, `newline=""` |

---

## 🏋️ Exercises

हर file `lesson-10-files` folder के अंदर बनाएँ और run करें। पहले खुद try करें, फिर solution check करें।

💡 Solutions `solutions/` में हैं, यानी एक folder और अंदर, इसलिए lesson folder तक पहुँचने के लिए वे `Path(__file__).parent.parent` use करते हैं। आपकी अपनी files सीधे `lesson-10-files` में होंगी, इसलिए वे `Path(__file__).parent` use कर सकती हैं।

### Exercise 1 — Notes लिखना और पढ़ना 🟢 Easy
`ex1_write_notes.py` बनाएँ। ये 3 notes `output/notes.txt` में लिखें, हर note अलग line में, फिर file वापस पढ़ें और हर line को number के साथ print करें:
```
1. Learn file handling
2. Practice with CSV
3. Build the log analyzer
```
✅ Solution: [`solutions/ex1_write_notes.py`](solutions/ex1_write_notes.py)

### Exercise 2 — Text statistics 🟢 Easy
`ex2_text_stats.py` बनाएँ। `sample_data/docs/rag.txt` पढ़ें और print करें:
```
File       : rag.txt
Lines      : 5
Words      : 51
Characters : 300
Longest line: Those chunks are added to the prompt, so the AI answers from your own data.
```
✅ Solution: [`solutions/ex2_text_stats.py`](solutions/ex2_text_stats.py)

### Exercise 3 — Error extractor 🟡 Medium
`ex3_error_extractor.py` बनाएँ। `sample_data/app.log` पढ़ें, सिर्फ़ ERROR lines को `output/errors.log` में save करें, और एक छोटी table print करें (time, service, message):
```
Found 4 errors, saved to errors.log
  10:02:30  payments-api  Database timeout after 30 s
  10:05:44  auth-service  Invalid token for user 1042
  10:09:15  payments-api  Disk usage at 95%
  10:12:47  auth-service  Database timeout after 30 s
```
✅ Solution: [`solutions/ex3_error_extractor.py`](solutions/ex3_error_extractor.py)

### Exercise 4 — CSV cost report 🟡 Medium
`ex4_csv_cost_report.py` बनाएँ। `sample_data/servers.csv` पढ़ें, एक `monthly_cost` column add करें (`cost_per_hour × 730`, 2 decimals तक round), सारे columns `output/cost_report.csv` में save करें, और print करें:
```
Servers        : 5
Total monthly  : $325.87
Most expensive : db-1 ($140.16)
Saved          : cost_report.csv
```
✅ Solution: [`solutions/ex4_csv_cost_report.py`](solutions/ex4_csv_cost_report.py)

### Exercise 5 — CSV में save करने वाला document chunker 🔴 Hard
`ex5_doc_chunker.py` बनाएँ। `sample_data/docs/` की **हर** `.txt` file के लिए:
1. Text को **20 words** के chunks में divide करें (कोई word बीच से न कटे)
2. हर chunk को `rag-1`, `rag-2`... जैसा id दें
3. सारे chunks `output/chunks.csv` में `doc`, `chunk_id`, `word_count`, `text` columns के साथ save करें

Print करें:
```
kubernetes.txt   -> 3 chunks
python.txt       -> 2 chunks
rag.txt          -> 3 chunks
Total chunks: 8 -> saved to chunks.csv
First chunk : Kubernetes is a system for running containers across many se...
```
💡 Hint: `words = text.split()`, फिर `range(0, len(words), 20)` के हर `i` के लिए `" ".join(words[i:i + 20])`। **Words** से split करना characters से split करने (Lesson 06) से बेहतर है, क्योंकि कोई word बीच से नहीं कटता।

✅ Solution: [`solutions/ex5_doc_chunker.py`](solutions/ex5_doc_chunker.py)

---

➡️ **Next:** Lesson 11 — JSON और YAML: cloud configs और AI APIs के formats
