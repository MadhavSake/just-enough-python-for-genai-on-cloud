# Lesson 16 — Project #2: AI-Assisted Log Analyzer

🌐 **English** | [हिंदी](README.hi.md)

🎯 **Interview prep:** [Interview questions & answers](interview-questions.md) for this project

When something breaks in production, an engineer opens the logs: thousands of lines across many services. In this project you build a tool that does the first part of that job for you:

1. **reads** log files from several services
2. **finds and groups** the problems (warnings, errors, crashes)
3. **asks an AI** for the most likely root causes, with secrets removed first
4. **writes a report** in Markdown (for people) and JSON (for other programs)

It uses **everything from Lessons 10–15** in one real program. The AI is a **local mock server** (like Lesson 14), so it's free, works offline, and needs no account. In Phase 4 you'll swap it for a real model on Amazon Bedrock or Vertex AI.

> 💡 This is the **optional** project of Phase 2. If you're in a hurry you can go to Phase 3, but building it is the best way to check that Lessons 10–15 really make sense together.

---

## What you'll practise

| Part of the project | Skill | From lesson |
|---|---|---|
| Read many `.log` files, skip bad lines | `pathlib`, `glob`, `open()`, `encoding` | 10 |
| Settings in `config.yaml`, report in JSON | YAML, JSON, `safe_load`, `json.dumps` | 11 |
| Clear config errors, AI retries, graceful fallback | custom exceptions, `try/except/else/finally`, backoff | 12 |
| Code split into modules, key in `.env` | `import`, `requirements.txt`, `python-dotenv`, `os.getenv` | 13 |
| Call the AI API | `requests.Session`, Bearer token, timeouts, status codes, `Retry-After` | 14 |
| `LogEntry`, `Summary`, `AIClient` | dataclasses, a class with methods, `asdict` | 15 |
| Counting, grouping, sorting | dicts, loops, `sorted(key=...)`, f-strings | 4–8 |

---

## Setup (one time)

From the repo folder, with your virtual environment active (Lesson 13):

```powershell
python -m pip install -r requirements.txt
copy lesson-16-project-log-analyzer\.env.example lesson-16-project-log-analyzer\.env
python lesson-16-project-log-analyzer\main.py
```

`.env` holds `AI_API_KEY=demo-key`, the key the mock server accepts. It's in `.gitignore`, so it is never committed.

---

## Project structure

```
lesson-16-project-log-analyzer/
├── config.yaml          settings (no secrets!)
├── .env.example         copy to .env - the API key goes there
├── requirements.txt
├── sample_logs/         api.log, payments.log, worker.log (+ a .txt that is ignored)
│
├── log_parser.py        Step 2  line -> LogEntry
├── config_loader.py     Step 1  config.yaml -> Config (checked)
├── log_stats.py         Step 3  entries -> Summary (counts + top problems)
├── prompt_builder.py    Step 4  Summary -> prompt text (secrets removed)
├── ai_client.py         Step 5  AIClient: key, timeout, retries
├── mock_ai_server.py    the fake AI service (you don't need to read it)
├── report_writer.py     Step 6  report.md + summary.json
├── main.py              Step 7  runs everything in order
└── solutions/           exercise solutions
```

```
 config.yaml ─► config_loader ─┐
 sample_logs ─► log_parser ────┼─► log_stats ─► prompt_builder ─► ai_client ─► report_writer ─► output/
          .env (API key) ──────┘                                    ▲
                                                           mock_ai_server (local)
```

**Each module has one job**, and every one of them can be run on its own (each ends with an `if __name__ == "__main__":` demo). Build and run them in this order:

| Step | File | Run it alone |
|---|---|---|
| 1 | [`config_loader.py`](config_loader.py) | `python lesson-16-project-log-analyzer\config_loader.py` |
| 2 | [`log_parser.py`](log_parser.py) | `python lesson-16-project-log-analyzer\log_parser.py` |
| 3 | [`log_stats.py`](log_stats.py) | `python lesson-16-project-log-analyzer\log_stats.py` |
| 4 | [`prompt_builder.py`](prompt_builder.py) | `python lesson-16-project-log-analyzer\prompt_builder.py` |
| 5 | [`ai_client.py`](ai_client.py) | `python lesson-16-project-log-analyzer\ai_client.py` |
| 6 | [`report_writer.py`](report_writer.py) | `python lesson-16-project-log-analyzer\report_writer.py` |
| 7 | [`main.py`](main.py) | `python lesson-16-project-log-analyzer\main.py` |

💡 The module names have no `01_` numbers, because a module you `import` can't start with a digit (see Common mistakes).

---

## Step 1: Settings — `config_loader.py`

[`config.yaml`](config.yaml) keeps everything you might want to change **out of the code**:

```yaml
project: shop-platform
logs_folder: sample_logs        # relative to THIS file
log_pattern: "*.log"
min_level: WARNING              # WARNING, ERROR and CRITICAL count as problems
top_problems: 5
output_folder: output

ai:
  enabled: true
  base_url: http://127.0.0.1:8766
  model: demo-small
  timeout_seconds: 5
  max_retries: 3
  start_mock_server: true
```

`load_config()` turns it into a `Config` **dataclass**, so the rest of the program writes `config.ai.model` instead of `data["ai"]["model"]`. Three ideas worth copying:

1. **Paths are relative to the config file**, not to the folder you run from:
   ```python
   base = path.parent
   logs_folder = (base / data["logs_folder"]).resolve()
   ```
   That's why `main.py` works from any folder.
2. **Every problem becomes one `ConfigError`** with a clear message — never a raw `KeyError` or a stack trace for the user.
3. **All problems are collected first**, so the user can fix them in one go:
   ```
   Config error:
     - min_level must be one of ['DEBUG', 'INFO', 'WARNING', 'ERROR', 'CRITICAL'], got 'LOUD'
     - logs_folder not found: ...\output\nowhere
     - ai.base_url must start with http:// or https://
   ```

🔐 The **API key is not in `config.yaml`**. Config files are committed to git; secrets go in `.env` (Lesson 13).

---

## Step 2: Reading logs — `log_parser.py`

Every line has the same shape:

```
2026-12-01 09:10:03 ERROR api Database connection refused host=db-1 port=5432
<date>     <time>   <level> <service> <message ...>
```

```python
parts = line.strip().split(maxsplit=4)     # at most 5 pieces - the message keeps its spaces
date, time, level, service, message = parts
```

Each good line becomes a `LogEntry` dataclass with a `severity()` method (`0` for DEBUG … `4` for CRITICAL), so levels can be compared with `>=`.

Real logs are messy, so the parser **never crashes**:

| Problem | What the code does |
|---|---|
| a line with the wrong shape (`this line is broken`) | `parse_line()` returns `None`; the line is **counted** as skipped |
| a strange byte in the file | `open(..., errors="replace")` puts `�` instead of crashing |
| an empty line | skipped, not counted |
| other files in the folder (`README.txt`) | only files matching `log_pattern` are read |

```
Files: ['api.log', 'payments.log', 'worker.log']
Lines: 25 read, 24 parsed, 1 skipped
Worst entry: CRITICAL api: Out of memory: container OOMKilled limit=512Mi
```

💡 The timestamp stays a string: `"2026-12-01 09:10:03"` sorts correctly as text, so `min()` and `max()` give the first and last time without any date library.

---

## Step 3: Finding the problems — `log_stats.py`

Three similar errors should count as **one problem seen 3 times**, not three different problems. But their text differs (`Job 881`, `Job 882`…). `normalize()` hides the parts that change:

```python
normalize("Job 881 failed: timeout after 30s calling payments")
# 'Job <n> failed: timeout after <n> calling payments'
normalize("Database connection refused host=db-1 port=5432")
# 'Database connection refused host=<v> port=<v>'
```

`summarize()` then counts entries by level and by service, groups problems by their normalized pattern in a dict, and **ranks** the groups:

```python
ranked = sorted(groups.values(),
                key=lambda g: (-LEVELS.index(g.level), -g.count, g.first_seen))
```

Most **serious** first, then most **frequent**, then **earliest**. That's why a single `CRITICAL` out-of-memory crash comes before errors that happened 3 times — counting alone would hide it.

```
By level  : {'INFO': 9, 'WARNING': 4, 'ERROR': 10, 'CRITICAL': 1}
Problems  : 15 in 9 groups -> {'api': 7, 'payments': 4, 'worker': 4}
  [CRITICAL x1] Out of memory: container OOMKilled limit=<v>
  [ERROR x3] Database connection refused host=<v> port=<v>
  [ERROR x3] Gateway timeout after <n> order=<v>
```

---

## Step 4: The prompt — `prompt_builder.py`

We **don't** send thousands of raw log lines to the AI. We send the short summary from Step 3: fewer tokens means **lower cost, faster answers and better focus**.

Before anything leaves your computer, `redact()` removes secrets and personal data:

```
Before: Invalid token for user=alex@example.com token=sk-live-9f8e7d6c5b4a
After : Invalid token for user=<email> token=<redacted>
```

```python
key, sep, value = word.partition("=")      # "token=abc" -> ("token", "=", "abc")
```

The prompt (about 305 tokens with the system prompt):

```
Project: shop-platform
Time window: 2026-12-01 09:07:40 to 2026-12-01 10:40:11
Problems: 15 in 9 groups
Problems by service: api=7, payments=4, worker=4
Top problems:
1. [CRITICAL x1] services=api first=2026-12-01 10:30:12 | Out of memory: ... | example: ...
2. [ERROR x3] services=api first=2026-12-01 09:10:03 | Database connection refused ... | example: ...
...
What are the most likely root causes, and what should I check next?
```

`SYSTEM_PROMPT` tells the model its role and the answer format ("at most 3 short bullet points, most important first").

---

## Step 5: The AI client — `ai_client.py`

A class shaped like a real SDK client (Lesson 15): **create it once, then call `chat()`**.

```python
client = AIClient(base_url, api_key, model="demo-small", timeout=5, max_retries=3)
reply = client.chat(SYSTEM_PROMPT, prompt)     # -> AIReply(text, input_tokens, output_tokens)
```

Inside `chat()`, everything from Lessons 12 and 14:

| Situation | What happens |
|---|---|
| `200` | return an `AIReply` |
| `429`, `500`, `502`, `503`, `504` | **retry**, waiting `Retry-After` seconds (or 1, 2, 4… s) |
| `ConnectionError`, `Timeout` | retry with backoff |
| `400`, `401`, `404`… | raise `AIError` at once — retrying won't fix a wrong key |
| still failing after `max_retries` | raise `AIError("gave up after 3 retries ...")` |
| no API key | `AIError` already in `__init__`, before any call |

The mock server answers the **first** request with `503 model is warming up` and `Retry-After: 1`, so you see a retry happen:

```
  AI busy (HTTP 503), retrying in 1s (retry 1/3)
Likely root causes:
- Timeouts spread from a slow service to the services that call it: ...
tokens in/out: 8/37, HTTP calls: 2
wrong key: AIError: HTTP 401: {"error": "invalid or missing API key"}
  AI busy (ConnectionError), retrying in 1s (retry 1/1)
server down: AIError: gave up after 1 retries (ConnectionError)
no key: AIError: no API key - set AI_API_KEY in your .env file
```

💡 `@staticmethod` above `_retry_after` means the method doesn't use `self` — it's a helper that just lives inside the class.

---

## Step 6: The report — `report_writer.py`

Two outputs from the same data:

| File | For | How |
|---|---|---|
| `output/report.md` | people — opens nicely on GitHub, in VS Code, in a ticket | a list of lines joined with `"\n"` |
| `output/summary.json` | other programs — a dashboard, an alert, a chatbot | `asdict(summary)` + `json.dumps` |

```markdown
| # | Level | Count | Services | Pattern | First seen |
|---:|---|---:|---|---|---|
| 1 | CRITICAL | 1 | api | `Out of memory: container OOMKilled limit=<v>` | 2026-12-01 10:30:12 |
```

💡 The patterns are wrapped in backticks: without them, Markdown would treat `<v>` and `<n>` as HTML tags and **hide** them.

---

## Step 7: Putting it together — `main.py`

`main()` calls the steps in order. It returns `0` (success) or `1` (failure), and `sys.exit(main(sys.argv[1:]))` passes that to the terminal — scripts and CI pipelines use this **exit code** to know whether it worked.

```python
config = load_config(config_path_from_args(args))
result = read_logs(config.logs_folder, config.log_pattern)
summary = summarize(result.entries, config.min_level, config.top_problems)
reply, note = ask_ai(config, build_prompt(config.project, summary), args)
save_report(config.output_folder, build_markdown(...), build_data(...))
```

`sys.argv` is the list of words typed after the script name:

| Command | Effect |
|---|---|
| `python ...\main.py` | everything, using `config.yaml` |
| `python ...\main.py --no-ai` | skip the AI step |
| `python ...\main.py my_config.yaml` | use another config file |

**Graceful degradation:** the AI step is a bonus. If there is no key, the AI is disabled, or it keeps failing, `ask_ai()` returns `(None, reason)` and **the report is still written**. A monitoring tool must never fail because a helper service is down.

Full run:

```
== Log analyzer: shop-platform ==
Files    : api.log, payments.log, worker.log
Lines    : 25 read, 24 parsed, 1 skipped
Problems : 15 (WARNING and above) in 9 groups
Window   : 2026-12-01 09:07:40 -> 2026-12-01 10:40:11
Top problems:
  1. [CRITICAL x1] Out of memory: container OOMKilled limit=<v>  (api)
  2. [ERROR x3] Database connection refused host=<v> port=<v>  (api)
  3. [ERROR x3] Gateway timeout after <n> order=<v>  (payments)
  4. [ERROR x3] Job <n> failed: timeout after <n> calling payments  (worker)
  5. [ERROR x1] Invalid token for user=<v> token=<v>  (api)
Asking AI (demo-small, about 305 tokens)...
  AI busy (HTTP 503), retrying in 1s (retry 1/3)
Likely root causes:
- A container was OOMKilled: its memory limit is too low or the app leaks memory. Check its memory usage and raise the limit.
- The database refused connections: check that it is running and that the network / firewall allows its port.
- Timeouts spread from a slow service to the services that call it: fix the earliest timeout first, then add retries with backoff.
Report   : output/report.md, output/summary.json
```

Without a `.env` file, the same run ends with:

```
AI summary skipped (no API key - set AI_API_KEY in your .env file)
Report   : output/report.md, output/summary.json
```

### 🌍 Where is this used in real projects?

This is a small version of real incident tools. On the cloud, the same design looks like this:

| This project | On AWS | On Google Cloud |
|---|---|---|
| `sample_logs/` | CloudWatch Logs, or log files in S3 | Cloud Logging, or files in Cloud Storage |
| `main.py` run by hand | a Lambda function run on a schedule or by an alarm | a Cloud Run job / Cloud Function |
| `config.yaml` | Lambda environment variables / SSM Parameter Store | environment variables |
| `.env` API key | Secrets Manager (or IAM — no key at all) | Secret Manager (or a service account) |
| `mock_ai_server.py` | Amazon Bedrock | Vertex AI (Gemini) |
| `report.md` / `summary.json` | posted to Slack / a ticket, saved to S3 | posted to Chat / a ticket, saved to Cloud Storage |

The parts that matter most stay the same: **summarize before sending, redact secrets, set timeouts, retry only what can succeed, and never let the AI step break the report.**

---

## ⚠️ Common mistakes

### 1. Paths relative to where you *run* the program
```python
❌ open("config.yaml")        # works only if you run from the project folder
```
```
FileNotFoundError: [Errno 2] No such file or directory: 'config.yaml'
```
✅ Build paths from the file's own location: `Path(__file__).parent / "config.yaml"` — and inside the config, make paths relative to the config file (Step 1).

### 2. Naming your file like a library
```python
❌ # a file called yaml.py (or requests.py, json.py) in your project
import yaml
yaml.safe_load("a: 1")
```
```
AttributeError: module 'yaml' has no attribute 'safe_load' (consider renaming '...\yaml.py' if it has the same name as a library you intended to import)
```
✅ Python imports **your** `yaml.py` instead of the library. Use names like `config_loader.py`.

### 3. A module name that starts with a number
```python
❌ import 01_parser
```
```
SyntaxError: invalid decimal literal
```
✅ Module names follow variable-name rules: `log_parser.py`.

### 4. Importing a project module from another folder
```python
❌ # a script in a different folder
from log_stats import summarize
```
```
ModuleNotFoundError: No module named 'log_stats'
```
✅ Python looks for modules next to the script you run. The solutions add the project folder first: `sys.path.insert(0, str(PROJECT))`. (Real projects install their code as a package instead.)

### 5. Forgetting to create `.env` (no error — on purpose!)
```
AI summary skipped (no API key - set AI_API_KEY in your .env file)
```
✅ `copy .env.example .env`. The program tells you what's missing instead of crashing — design your own tools the same way.

### 6. Putting the API key in `config.yaml` 🔴 (no error, leaked secret!)
```yaml
❌ ai:
  api_key: sk-live-...         # config.yaml is committed to git
```
✅ Secrets in `.env` (ignored by git) or a secrets manager. Bots scan public repos for keys within minutes.

### 7. Sending raw logs to an AI 🔴 (no error, privacy leak!)
```python
❌ prompt = open("api.log").read()      # emails, tokens, customer data - all sent out
```
✅ Summarize first, then `redact()`. You also pay for every token you send.

### 8. Catching every error and hiding it 🔴 (no error, no clue what went wrong!)
```python
❌ try:
    reply = client.chat(SYSTEM_PROMPT, prompt)
except Exception:
    pass
```
✅ Catch the **specific** error (`AIError`), and keep its message: `ask_ai()` returns the reason, which ends up in the console and the report.

---

## Quick recap

| Idea | In this project |
|---|---|
| One job per module | parser, stats, prompt, client, report, main |
| Every module runs alone | `if __name__ == "__main__":` demo in each |
| Settings vs secrets | `config.yaml` (committed) vs `.env` (never committed) |
| Paths that work from anywhere | `Path(__file__).parent`, config-relative paths |
| Validate input early | `ConfigError` lists all problems at once |
| Messy data never crashes | skipped lines are counted, `errors="replace"` |
| Group similar messages | `normalize()` → `<n>`, `<v>` |
| Rank by severity, then count | `sorted(key=lambda g: (-level, -count, first_seen))` |
| Small, safe prompts | summary instead of raw logs + `redact()` |
| Retry only what can succeed | 429/5xx/network → retry; 400/401 → `AIError` |
| Graceful degradation | no AI → the report is still written |
| Exit codes | `sys.exit(main(...))`: `0` ok, `1` failed |

---

## 🏋️ Exercises — extend the project

Write each exercise as a new file in `solutions/` style: add the project folder to `sys.path`, then import the project's modules. Try first, then check the solution.

### Exercise 1 — Problems per hour 🟢 Easy
Create `ex1_problems_per_hour.py`. Count problem entries (WARNING and above) per hour and print a small text chart:
```
2026-12-01 09:00  ########## 10
2026-12-01 10:00  #####      5
```
💡 `entry.timestamp[:13]` is `"2026-12-01 09"`.

✅ Solution: [`solutions/ex1_problems_per_hour.py`](solutions/ex1_problems_per_hour.py)

### Exercise 2 — Only some services 🟢 Easy
Create `ex2_service_filter.py` with `only_services(entries, services)` (not case-sensitive). Summarize only `["payments", "worker"]`, then only `["API"]`, with `min_level="ERROR"` and `top=2`:
```
['payments', 'worker']: 13 entries, 6 errors
  [ERROR x3] Gateway timeout after <n> order=<v>
  [ERROR x3] Job <n> failed: timeout after <n> calling payments
['API']: 11 entries, 5 errors
  [CRITICAL x1] Out of memory: container OOMKilled limit=<v>
  [ERROR x3] Database connection refused host=<v> port=<v>
```
✅ Solution: [`solutions/ex2_service_filter.py`](solutions/ex2_service_filter.py)

### Exercise 3 — Export to CSV 🟡 Medium
Create `ex3_export_csv.py`. Save the top 5 problem groups to `output/problems.csv` with `csv.DictWriter` (columns: level, count, services, pattern, first_seen, last_seen; join several services with `;`). Then read the file back with `csv.DictReader` and print:
```
Saved 5 rows to output/problems.csv
CRITICAL   1  api       Out of memory: container OOMKilled limit=<v>
ERROR      3  api       Database connection refused host=<v> port=<v>
ERROR      3  payments  Gateway timeout after <n> order=<v>
ERROR      3  worker    Job <n> failed: timeout after <n> calling payments
ERROR      1  api       Invalid token for user=<v> token=<v>
```
✅ Solution: [`solutions/ex3_export_csv.py`](solutions/ex3_export_csv.py)

### Exercise 4 — Alert rules 🟡 Medium
Create `ex4_alert_rules.py`. Read these rules with `yaml.safe_load` (from a string, or add them to a config file):
```yaml
alerts:
  max_error_rate: 0.48     # alert if more than 48% of a service's lines are ERROR or worse
  min_lines: 5             # ignore services with too few lines to judge
```
For each service, compute errors / total lines and print:
```
api        5/11  errors =  45%  ok
payments   3/6   errors =  50%  ALERT
worker     3/7   errors =  43%  ok
1 alert(s) above 48%
```
✅ Solution: [`solutions/ex4_alert_rules.py`](solutions/ex4_alert_rules.py)

### Exercise 5 — Cache AI answers + a token budget 🔴 Hard
AI calls cost money, and the same logs often get analysed twice. Create `ex5_cached_ai_client.py`:
- `class CachedAIClient(AIClient)` — **inherits** from the project's client. Its `chat()` first looks in `output/ai_cache.json`; if the same model + system + prompt is there, it returns the saved `AIReply` with **no HTTP call**. Otherwise it calls `super().chat(...)` and saves the answer.
- `prompt_within_budget(project, entries, max_tokens, top=5)` — builds the prompt, and while it is over `max_tokens` (use `estimate_tokens`), tries again with one problem group fewer (never fewer than 1).

With a budget of 250 tokens, call `chat()` twice with the same prompt:
```
Prompt uses top 3 problems, about 225 tokens (budget 250)
Run 1:
  AI busy (HTTP 503), retrying in 1s (retry 1/3)
  - A container was OOMKilled: its memory limit is too low or the app le...
Run 2:
  (from cache - no API call)
  - A container was OOMKilled: its memory limit is too low or the app le...
HTTP calls in total: 2
```
(2 calls = the 503 and its retry. Run 2 makes none.)

✅ Solution: [`solutions/ex5_cached_ai_client.py`](solutions/ex5_cached_ai_client.py)

---

## 🎉 Phase 2 complete!

You built a real, multi-module tool: config, file parsing, grouping, secret redaction, an API client with retries, and reports — with clear errors everywhere. That's the shape of most cloud automation scripts you'll write.

➡️ **Next:** [Lesson 17](../lesson-17-aws-boto3-basics/) — Phase 3 — Python on the Cloud. First, setting up an AWS account **safely** (billing alerts, no root keys), then **boto3**.
