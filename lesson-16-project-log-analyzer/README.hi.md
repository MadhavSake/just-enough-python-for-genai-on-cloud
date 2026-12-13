# Lesson 16 — Project #2: AI-Assisted Log Analyzer

🌐 [English](README.md) | **हिंदी**

🎯 **Interview prep:** इस project के [Interview questions & answers](interview-questions.hi.md)

Production में कुछ break होता है, तो engineer logs खोलता है: कई services की हज़ारों lines। इस project में आप एक tool बनाएँगे जो उस काम का पहला हिस्सा आपके लिए करता है:

1. कई services की log files **read** करता है
2. problems (warnings, errors, crashes) **ढूँढकर group** करता है
3. पहले secrets हटाकर, **AI से** सबसे likely root causes **पूछता है**
4. Markdown (लोगों के लिए) और JSON (दूसरे programs के लिए) में **report लिखता है**

यह **Lessons 10–15 का सब कुछ** एक real program में use करता है। AI एक **local mock server** है (Lesson 14 जैसा), इसलिए free है, offline चलता है, और कोई account नहीं चाहिए। Phase 4 में आप इसे Amazon Bedrock या Vertex AI के real model से बदलेंगे।

> 💡 यह Phase 2 का **optional** project है। जल्दी हो तो Phase 3 पर जा सकते हैं, लेकिन Lessons 10–15 सच में साथ में समझ आए हैं या नहीं, यह check करने का सबसे अच्छा तरीका इसे बनाना है।

---

## आप क्या practise करेंगे

| Project का हिस्सा | Skill | Lesson |
|---|---|---|
| कई `.log` files read करना, bad lines skip करना | `pathlib`, `glob`, `open()`, `encoding` | 10 |
| `config.yaml` में settings, JSON में report | YAML, JSON, `safe_load`, `json.dumps` | 11 |
| Clear config errors, AI retries, graceful fallback | custom exceptions, `try/except/else/finally`, backoff | 12 |
| Modules में बँटा code, `.env` में key | `import`, `requirements.txt`, `python-dotenv`, `os.getenv` | 13 |
| AI API call करना | `requests.Session`, Bearer token, timeouts, status codes, `Retry-After` | 14 |
| `LogEntry`, `Summary`, `AIClient` | dataclasses, methods वाली class, `asdict` | 15 |
| Counting, grouping, sorting | dicts, loops, `sorted(key=...)`, f-strings | 4–8 |

---

## Setup (एक बार)

Repo folder से, virtual environment active करके (Lesson 13):

```powershell
python -m pip install -r requirements.txt
copy lesson-16-project-log-analyzer\.env.example lesson-16-project-log-analyzer\.env
python lesson-16-project-log-analyzer\main.py
```

`.env` में `AI_API_KEY=demo-key` है — वो key जो mock server accept करता है। यह `.gitignore` में है, इसलिए कभी commit नहीं होती।

---

## Project structure

```
lesson-16-project-log-analyzer/
├── config.yaml          settings (कोई secrets नहीं!)
├── .env.example         इसे .env में copy करो - API key वहाँ जाती है
├── requirements.txt
├── sample_logs/         api.log, payments.log, worker.log (+ एक .txt जो ignore होती है)
│
├── log_parser.py        Step 2  line -> LogEntry
├── config_loader.py     Step 1  config.yaml -> Config (checked)
├── log_stats.py         Step 3  entries -> Summary (counts + top problems)
├── prompt_builder.py    Step 4  Summary -> prompt text (secrets हटाकर)
├── ai_client.py         Step 5  AIClient: key, timeout, retries
├── mock_ai_server.py    fake AI service (इसे पढ़ना ज़रूरी नहीं)
├── report_writer.py     Step 6  report.md + summary.json
├── main.py              Step 7  सब कुछ order में run करता है
└── solutions/           exercise solutions
```

```
 config.yaml ─► config_loader ─┐
 sample_logs ─► log_parser ────┼─► log_stats ─► prompt_builder ─► ai_client ─► report_writer ─► output/
          .env (API key) ──────┘                                    ▲
                                                           mock_ai_server (local)
```

**हर module का एक ही job है**, और हर एक अकेले run हो सकता है (हर file के end में `if __name__ == "__main__":` demo है)। इसी order में बनाओ और run करो:

| Step | File | अकेले run करो |
|---|---|---|
| 1 | [`config_loader.py`](config_loader.py) | `python lesson-16-project-log-analyzer\config_loader.py` |
| 2 | [`log_parser.py`](log_parser.py) | `python lesson-16-project-log-analyzer\log_parser.py` |
| 3 | [`log_stats.py`](log_stats.py) | `python lesson-16-project-log-analyzer\log_stats.py` |
| 4 | [`prompt_builder.py`](prompt_builder.py) | `python lesson-16-project-log-analyzer\prompt_builder.py` |
| 5 | [`ai_client.py`](ai_client.py) | `python lesson-16-project-log-analyzer\ai_client.py` |
| 6 | [`report_writer.py`](report_writer.py) | `python lesson-16-project-log-analyzer\report_writer.py` |
| 7 | [`main.py`](main.py) | `python lesson-16-project-log-analyzer\main.py` |

💡 Module names में `01_` numbers नहीं हैं, क्योंकि जिस module को `import` करते हैं उसका name digit से शुरू नहीं हो सकता (Common mistakes देखो)।

---

## Step 1: Settings — `config_loader.py`

[`config.yaml`](config.yaml) वो सब कुछ **code से बाहर** रखता है जो आप change करना चाहें:

```yaml
project: shop-platform
logs_folder: sample_logs        # इसी file के relative
log_pattern: "*.log"
min_level: WARNING              # WARNING, ERROR और CRITICAL problems गिने जाते हैं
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

`load_config()` इसे एक `Config` **dataclass** में बदलता है, ताकि बाकी program `data["ai"]["model"]` की जगह `config.ai.model` लिखे। Copy करने लायक तीन ideas:

1. **Paths config file के relative होते हैं**, उस folder के नहीं जहाँ से आप run करते हो:
   ```python
   base = path.parent
   logs_folder = (base / data["logs_folder"]).resolve()
   ```
   इसीलिए `main.py` किसी भी folder से चलता है।
2. **हर problem एक `ConfigError` बनती है**, clear message के साथ — user को कभी raw `KeyError` या stack trace नहीं दिखता।
3. **सारी problems पहले collect होती हैं**, ताकि user सब एक बार में fix कर सके:
   ```
   Config error:
     - min_level must be one of ['DEBUG', 'INFO', 'WARNING', 'ERROR', 'CRITICAL'], got 'LOUD'
     - logs_folder not found: ...\output\nowhere
     - ai.base_url must start with http:// or https://
   ```

🔐 **API key `config.yaml` में नहीं है।** Config files git में commit होती हैं; secrets `.env` में जाते हैं (Lesson 13)।

---

## Step 2: Logs read करना — `log_parser.py`

हर line का shape same है:

```
2026-12-01 09:10:03 ERROR api Database connection refused host=db-1 port=5432
<date>     <time>   <level> <service> <message ...>
```

```python
parts = line.strip().split(maxsplit=4)     # ज़्यादा से ज़्यादा 5 pieces - message के spaces बने रहते हैं
date, time, level, service, message = parts
```

हर अच्छी line एक `LogEntry` dataclass बनती है, जिसमें `severity()` method है (DEBUG के लिए `0` … CRITICAL के लिए `4`), ताकि levels को `>=` से compare कर सकें।

Real logs messy होते हैं, इसलिए parser **कभी crash नहीं होता**:

| Problem | Code क्या करता है |
|---|---|
| गलत shape वाली line (`this line is broken`) | `parse_line()` `None` return करता है; line skipped में **count** होती है |
| file में कोई अजीब byte | `open(..., errors="replace")` crash की जगह `�` लगा देता है |
| empty line | skip, count नहीं होती |
| folder में दूसरी files (`README.txt`) | सिर्फ़ `log_pattern` से match होने वाली files read होती हैं |

```
Files: ['api.log', 'payments.log', 'worker.log']
Lines: 25 read, 24 parsed, 1 skipped
Worst entry: CRITICAL api: Out of memory: container OOMKilled limit=512Mi
```

💡 Timestamp string ही रहता है: `"2026-12-01 09:10:03"` text के रूप में सही sort होता है, इसलिए `min()` और `max()` बिना किसी date library के पहला और आख़िरी time दे देते हैं।

---

## Step 3: Problems ढूँढना — `log_stats.py`

तीन similar errors को **एक problem जो 3 बार दिखी** गिनना चाहिए, तीन अलग problems नहीं। पर उनका text अलग है (`Job 881`, `Job 882`…)। `normalize()` बदलने वाले parts छुपा देता है:

```python
normalize("Job 881 failed: timeout after 30s calling payments")
# 'Job <n> failed: timeout after <n> calling payments'
normalize("Database connection refused host=db-1 port=5432")
# 'Database connection refused host=<v> port=<v>'
```

फिर `summarize()` entries को level और service के हिसाब से count करता है, problems को उनके normalized pattern से एक dict में group करता है, और groups को **rank** करता है:

```python
ranked = sorted(groups.values(),
                key=lambda g: (-LEVELS.index(g.level), -g.count, g.first_seen))
```

पहले सबसे **serious**, फिर सबसे **frequent**, फिर सबसे **पहले** वाली। इसीलिए एक अकेला `CRITICAL` out-of-memory crash उन errors से पहले आता है जो 3 बार हुए — सिर्फ़ count करते तो यह छुप जाता।

```
By level  : {'INFO': 9, 'WARNING': 4, 'ERROR': 10, 'CRITICAL': 1}
Problems  : 15 in 9 groups -> {'api': 7, 'payments': 4, 'worker': 4}
  [CRITICAL x1] Out of memory: container OOMKilled limit=<v>
  [ERROR x3] Database connection refused host=<v> port=<v>
  [ERROR x3] Gateway timeout after <n> order=<v>
```

---

## Step 4: Prompt — `prompt_builder.py`

हम AI को हज़ारों raw log lines **नहीं** भेजते। Step 3 का short summary भेजते हैं: कम tokens मतलब **कम cost, fast answers और better focus**।

आपके computer से कुछ भी बाहर जाने से पहले, `redact()` secrets और personal data हटा देता है:

```
Before: Invalid token for user=alex@example.com token=sk-live-9f8e7d6c5b4a
After : Invalid token for user=<email> token=<redacted>
```

```python
key, sep, value = word.partition("=")      # "token=abc" -> ("token", "=", "abc")
```

Prompt (system prompt के साथ लगभग 305 tokens):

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

`SYSTEM_PROMPT` model को उसका role और answer format बताता है ("at most 3 short bullet points, most important first")।

---

## Step 5: AI client — `ai_client.py`

Real SDK client जैसी एक class (Lesson 15): **एक बार बनाओ, फिर `chat()` call करो**।

```python
client = AIClient(base_url, api_key, model="demo-small", timeout=5, max_retries=3)
reply = client.chat(SYSTEM_PROMPT, prompt)     # -> AIReply(text, input_tokens, output_tokens)
```

`chat()` के अंदर Lessons 12 और 14 का सब कुछ:

| Situation | क्या होता है |
|---|---|
| `200` | `AIReply` return |
| `429`, `500`, `502`, `503`, `504` | **retry**, `Retry-After` seconds wait करके (या 1, 2, 4… s) |
| `ConnectionError`, `Timeout` | backoff के साथ retry |
| `400`, `401`, `404`… | तुरंत `AIError` raise — retry से गलत key ठीक नहीं होगी |
| `max_retries` के बाद भी fail | `AIError("gave up after 3 retries ...")` raise |
| API key नहीं है | `__init__` में ही `AIError`, किसी call से पहले |

Mock server **पहली** request का जवाब `503 model is warming up` और `Retry-After: 1` से देता है, ताकि आप retry होते देखो:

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

💡 `_retry_after` के ऊपर `@staticmethod` का मतलब है कि यह method `self` use नहीं करता — यह बस class के अंदर रहने वाला एक helper है।

---

## Step 6: Report — `report_writer.py`

Same data से दो outputs:

| File | किसके लिए | कैसे |
|---|---|---|
| `output/report.md` | लोगों के लिए — GitHub, VS Code, ticket में अच्छे से खुलता है | lines की list, `"\n"` से joined |
| `output/summary.json` | दूसरे programs के लिए — dashboard, alert, chatbot | `asdict(summary)` + `json.dumps` |

```markdown
| # | Level | Count | Services | Pattern | First seen |
|---:|---|---:|---|---|---|
| 1 | CRITICAL | 1 | api | `Out of memory: container OOMKilled limit=<v>` | 2026-12-01 10:30:12 |
```

💡 Patterns backticks में हैं: इनके बिना Markdown `<v>` और `<n>` को HTML tags समझकर **छुपा** देता।

---

## Step 7: सब जोड़ना — `main.py`

`main()` steps को order में call करता है। यह `0` (success) या `1` (failure) return करता है, और `sys.exit(main(sys.argv[1:]))` उसे terminal को pass करता है — scripts और CI pipelines इस **exit code** से जानते हैं कि काम हुआ या नहीं।

```python
config = load_config(config_path_from_args(args))
result = read_logs(config.logs_folder, config.log_pattern)
summary = summarize(result.entries, config.min_level, config.top_problems)
reply, note = ask_ai(config, build_prompt(config.project, summary), args)
save_report(config.output_folder, build_markdown(...), build_data(...))
```

`sys.argv` उन words की list है जो script name के बाद type किए गए:

| Command | Effect |
|---|---|
| `python ...\main.py` | सब कुछ, `config.yaml` के साथ |
| `python ...\main.py --no-ai` | AI step skip |
| `python ...\main.py my_config.yaml` | दूसरी config file use करो |

**Graceful degradation:** AI step एक bonus है। Key नहीं है, AI disabled है, या बार-बार fail हो रहा है — तो `ask_ai()` `(None, reason)` return करता है और **report फिर भी लिखी जाती है**। Monitoring tool कभी इसलिए fail नहीं होना चाहिए कि एक helper service down है।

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

`.env` file के बिना, same run ऐसे end होता है:

```
AI summary skipped (no API key - set AI_API_KEY in your .env file)
Report   : output/report.md, output/summary.json
```

### 🌍 Real projects में यह कहाँ use होता है?

यह real incident tools का छोटा version है। Cloud पर same design ऐसा दिखता है:

| यह project | AWS पर | Google Cloud पर |
|---|---|---|
| `sample_logs/` | CloudWatch Logs, या S3 में log files | Cloud Logging, या Cloud Storage में files |
| हाथ से run किया `main.py` | schedule या alarm से चलने वाला Lambda function | Cloud Run job / Cloud Function |
| `config.yaml` | Lambda environment variables / SSM Parameter Store | environment variables |
| `.env` API key | Secrets Manager (या IAM — कोई key ही नहीं) | Secret Manager (या service account) |
| `mock_ai_server.py` | Amazon Bedrock | Vertex AI (Gemini) |
| `report.md` / `summary.json` | Slack / ticket में post, S3 में save | Chat / ticket में post, Cloud Storage में save |

सबसे important parts same रहते हैं: **भेजने से पहले summarize करो, secrets redact करो, timeouts set करो, सिर्फ़ वही retry करो जो succeed हो सकता है, और AI step को कभी report break मत करने दो।**

---

## ⚠️ Common mistakes

### 1. Paths जहाँ से program *run* करते हो उसके relative
```python
❌ open("config.yaml")        # सिर्फ़ तब चलता है जब project folder से run करो
```
```
FileNotFoundError: [Errno 2] No such file or directory: 'config.yaml'
```
✅ File की अपनी location से paths बनाओ: `Path(__file__).parent / "config.yaml"` — और config के अंदर paths को config file के relative रखो (Step 1)।

### 2. अपनी file का name library जैसा रखना
```python
❌ # project में yaml.py (या requests.py, json.py) नाम की file
import yaml
yaml.safe_load("a: 1")
```
```
AttributeError: module 'yaml' has no attribute 'safe_load' (consider renaming '...\yaml.py' if it has the same name as a library you intended to import)
```
✅ Python library की जगह **आपकी** `yaml.py` import करता है। `config_loader.py` जैसे names use करो।

### 3. Number से शुरू होने वाला module name
```python
❌ import 01_parser
```
```
SyntaxError: invalid decimal literal
```
✅ Module names variable-name rules follow करते हैं: `log_parser.py`।

### 4. दूसरे folder से project module import करना
```python
❌ # किसी दूसरे folder की script
from log_stats import summarize
```
```
ModuleNotFoundError: No module named 'log_stats'
```
✅ Python modules उस script के पास ढूँढता है जिसे आप run करते हो। Solutions पहले project folder add करते हैं: `sys.path.insert(0, str(PROJECT))`। (Real projects अपना code package के रूप में install करते हैं।)

### 5. `.env` बनाना भूल जाना (error नहीं — जानबूझकर!)
```
AI summary skipped (no API key - set AI_API_KEY in your .env file)
```
✅ `copy .env.example .env`। Program crash होने की जगह बताता है कि क्या missing है — अपने tools भी ऐसे ही design करो।

### 6. API key `config.yaml` में रखना 🔴 (error नहीं, secret leak!)
```yaml
❌ ai:
  api_key: sk-live-...         # config.yaml git में commit होती है
```
✅ Secrets `.env` (git ignore करता है) या secrets manager में। Bots public repos में keys कुछ ही minutes में ढूँढ लेते हैं।

### 7. AI को raw logs भेजना 🔴 (error नहीं, privacy leak!)
```python
❌ prompt = open("api.log").read()      # emails, tokens, customer data - सब बाहर चला गया
```
✅ पहले summarize करो, फिर `redact()`। आप भेजे गए हर token के पैसे भी देते हो।

### 8. हर error catch करके छुपा देना 🔴 (error नहीं, पता ही नहीं क्या गलत हुआ!)
```python
❌ try:
    reply = client.chat(SYSTEM_PROMPT, prompt)
except Exception:
    pass
```
✅ **Specific** error (`AIError`) catch करो, और उसका message रखो: `ask_ai()` reason return करता है, जो console और report दोनों में दिखता है।

---

## Quick recap

| Idea | इस project में |
|---|---|
| हर module का एक job | parser, stats, prompt, client, report, main |
| हर module अकेले चलता है | हर एक में `if __name__ == "__main__":` demo |
| Settings vs secrets | `config.yaml` (committed) vs `.env` (कभी committed नहीं) |
| कहीं से भी चलने वाले paths | `Path(__file__).parent`, config-relative paths |
| Input जल्दी validate करो | `ConfigError` सारी problems एक साथ बताता है |
| Messy data से crash नहीं | skipped lines count होती हैं, `errors="replace"` |
| Similar messages group करो | `normalize()` → `<n>`, `<v>` |
| पहले severity, फिर count से rank | `sorted(key=lambda g: (-level, -count, first_seen))` |
| छोटे, safe prompts | raw logs की जगह summary + `redact()` |
| सिर्फ़ वही retry जो succeed हो सके | 429/5xx/network → retry; 400/401 → `AIError` |
| Graceful degradation | AI नहीं → report फिर भी लिखी जाती है |
| Exit codes | `sys.exit(main(...))`: `0` ok, `1` failed |

---

## 🏋️ Exercises — project को आगे बढ़ाओ

हर exercise `solutions/` style में नई file बनाकर लिखो: project folder को `sys.path` में add करो, फिर project के modules import करो। पहले खुद try करो, फिर solution देखो।

### Exercise 1 — हर hour की problems 🟢 Easy
`ex1_problems_per_hour.py` बनाओ। Problem entries (WARNING और ऊपर) को हर hour के हिसाब से count करो और एक छोटा text chart print करो:
```
2026-12-01 09:00  ########## 10
2026-12-01 10:00  #####      5
```
💡 `entry.timestamp[:13]` है `"2026-12-01 09"`।

✅ Solution: [`solutions/ex1_problems_per_hour.py`](solutions/ex1_problems_per_hour.py)

### Exercise 2 — सिर्फ़ कुछ services 🟢 Easy
`ex2_service_filter.py` बनाओ, जिसमें `only_services(entries, services)` हो (case-sensitive नहीं)। `min_level="ERROR"` और `top=2` के साथ पहले सिर्फ़ `["payments", "worker"]`, फिर सिर्फ़ `["API"]` summarize करो:
```
['payments', 'worker']: 13 entries, 6 errors
  [ERROR x3] Gateway timeout after <n> order=<v>
  [ERROR x3] Job <n> failed: timeout after <n> calling payments
['API']: 11 entries, 5 errors
  [CRITICAL x1] Out of memory: container OOMKilled limit=<v>
  [ERROR x3] Database connection refused host=<v> port=<v>
```
✅ Solution: [`solutions/ex2_service_filter.py`](solutions/ex2_service_filter.py)

### Exercise 3 — CSV में export 🟡 Medium
`ex3_export_csv.py` बनाओ। Top 5 problem groups को `csv.DictWriter` से `output/problems.csv` में save करो (columns: level, count, services, pattern, first_seen, last_seen; कई services हों तो `;` से join करो)। फिर file को `csv.DictReader` से वापस read करके print करो:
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
`ex4_alert_rules.py` बनाओ। ये rules `yaml.safe_load` से read करो (string से, या किसी config file में add करके):
```yaml
alerts:
  max_error_rate: 0.48     # किसी service की 48% से ज़्यादा lines ERROR या उससे बुरी हों तो alert
  min_lines: 5             # बहुत कम lines वाली services को judge मत करो
```
हर service के लिए errors / total lines निकालो और print करो:
```
api        5/11  errors =  45%  ok
payments   3/6   errors =  50%  ALERT
worker     3/7   errors =  43%  ok
1 alert(s) above 48%
```
✅ Solution: [`solutions/ex4_alert_rules.py`](solutions/ex4_alert_rules.py)

### Exercise 5 — AI answers cache + token budget 🔴 Hard
AI calls के पैसे लगते हैं, और same logs अक्सर दो बार analyse होते हैं। `ex5_cached_ai_client.py` बनाओ:
- `class CachedAIClient(AIClient)` — project के client से **inherit** करती है। इसका `chat()` पहले `output/ai_cache.json` में देखता है; same model + system + prompt वहाँ है, तो saved `AIReply` return करता है, **बिना HTTP call के**। नहीं है, तो `super().chat(...)` call करके answer save करता है।
- `prompt_within_budget(project, entries, max_tokens, top=5)` — prompt बनाता है, और जब तक वो `max_tokens` से ऊपर है (`estimate_tokens` use करो), एक problem group कम करके फिर try करता है (1 से कम कभी नहीं)।

250 tokens के budget के साथ, same prompt से `chat()` दो बार call करो:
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
(2 calls = 503 और उसका retry। Run 2 में कोई call नहीं।)

✅ Solution: [`solutions/ex5_cached_ai_client.py`](solutions/ex5_cached_ai_client.py)

---

## 🎉 Phase 2 complete!

आपने एक real, multi-module tool बनाया: config, file parsing, grouping, secret redaction, retries वाला API client, और reports — हर जगह clear errors के साथ। आगे आप जो cloud automation scripts लिखेंगे, उनमें से ज़्यादातर का shape यही होता है।

➡️ **Next:** [Lesson 17](../lesson-17-aws-boto3-basics/) — Phase 3 — Python on the Cloud। पहले AWS account **safely** setup करना (billing alerts, कोई root keys नहीं), फिर **boto3**।
