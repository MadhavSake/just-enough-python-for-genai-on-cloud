# Lesson 16 — Interview Questions & Answers

🌐 **English** | [हिंदी](interview-questions.hi.md) · ⬅️ [Back to project](README.md)

Levels: 🟢 Basic · 🟡 Intermediate · 🔴 Tricky

---

### 1. Walk me through how this log analyzer works. 🟢

<details>
<summary>👀 Show answer</summary>

It loads and validates `config.yaml`, reads every `*.log` file into `LogEntry` objects (skipping bad lines), groups problems by a normalized pattern and ranks them, builds a short prompt with secrets redacted, asks an AI for root causes (with timeout and retries), and writes `report.md` and `summary.json`. If the AI step fails, the report is still written.

</details>

---

### 2. Why split the program into several modules instead of one file? 🟢

<details>
<summary>👀 Show answer</summary>

Each module has one job, so it's easier to read, test and change. You can run each one alone, reuse `log_parser` in another tool, or swap `ai_client` for a Bedrock client without touching the parser. Bugs are also easier to locate.

</details>

---

### 3. What goes in `config.yaml` and what goes in `.env`? Why? 🟢

<details>
<summary>👀 Show answer</summary>

`config.yaml` holds settings that are safe to share and commit (folders, levels, model name, timeouts). `.env` holds **secrets** (API keys) and is in `.gitignore`. Secrets in a committed file get leaked; on the cloud they move to Secrets Manager / Secret Manager.

</details>

---

### 4. Why are paths in the config resolved relative to the config file? 🟡

<details>
<summary>👀 Show answer</summary>

So the program works no matter which folder you run it from. A plain relative path like `sample_logs` is resolved against the **current working directory**, which changes between your terminal, a scheduler and a CI job.

</details>

---

### 5. Why does `check_config` collect all problems before raising? 🟡

<details>
<summary>👀 Show answer</summary>

So the user can fix everything in one go instead of fix-run-fail again for each setting. It raises one `ConfigError` with a clear list — no raw `KeyError` or stack trace.

</details>

---

### 6. How does the parser deal with bad data? 🟡

<details>
<summary>👀 Show answer</summary>

Lines with the wrong shape return `None` and are **counted** as skipped (so you notice if a format changes); empty lines are ignored; `errors="replace"` handles strange bytes; only files matching the pattern are read. One bad line never stops the whole report.

</details>

---

### 7. Why normalize messages before grouping? 🟡

<details>
<summary>👀 Show answer</summary>

Messages differ only by ids and values (`Job 881`, `Job 882`). Replacing numbers with `<n>` and `key=value` values with `<v>` makes them one group with a count, which shows the real pattern and keeps the AI prompt short.

</details>

---

### 8. Why rank problems by severity before count? 🔴

<details>
<summary>👀 Show answer</summary>

Counting alone hides rare but serious events: one `CRITICAL` OOMKilled crash matters more than three warnings. The sort key `(-level, -count, first_seen)` puts the most serious first, then the most frequent, then the earliest (often closest to the root cause).

</details>

---

### 9. Why not send the raw log files to the AI? 🟢

<details>
<summary>👀 Show answer</summary>

Cost (you pay per token), context limits (large logs don't fit), quality (a focused summary gives better answers) and privacy (raw logs contain emails, tokens and customer data).

</details>

---

### 10. What does `redact()` do and what are its limits? 🟡

<details>
<summary>👀 Show answer</summary>

It replaces emails, `token=`/`password=`/`secret=` values and `sk-` style keys with placeholders before text leaves the machine. It is a simple word-based filter: it can miss secrets in other formats. In production, use stricter rules or a PII-detection service, and log less sensitive data in the first place.

</details>

---

### 11. Which AI errors are retried and which are not? Why? 🟡

<details>
<summary>👀 Show answer</summary>

Retried: `429` (rate limit), `500/502/503/504` (temporary server problems), connection errors and timeouts — they can succeed later. Not retried: `400`, `401`, `403`, `404` — a bad request or wrong key will fail the same way every time, so the client raises `AIError` at once.

</details>

---

### 12. How long does the client wait between retries? 🟡

<details>
<summary>👀 Show answer</summary>

It uses the server's `Retry-After` header when it is a number; otherwise exponential backoff: 1, 2, 4… seconds. It stops after `max_retries` and raises `AIError`. Production code often adds random jitter so many clients don't retry at the same moment.

</details>

---

### 13. Why does every request have a timeout? 🟢

<details>
<summary>👀 Show answer</summary>

Without one, `requests` can wait forever if the server hangs, and a scheduled job would never finish. The timeout turns a hang into a `Timeout` error that can be retried or reported.

</details>

---

### 14. What is graceful degradation here? 🔴

<details>
<summary>👀 Show answer</summary>

The AI summary is optional. If there is no key, AI is disabled, or calls keep failing, `ask_ai()` returns `(None, reason)` and the report is still written with a note. A monitoring tool must keep working when a helper service is down — that's exactly when you need it.

</details>

---

### 15. Why test against a mock AI server? 🟡

<details>
<summary>👀 Show answer</summary>

It's free, offline, fast and **predictable**: you can force a `503`, a `401` or a connection error and check your retry and error handling. Real APIs cost money, have rate limits and give different answers each time. Real projects use the same idea in automated tests.

</details>

---

### 16. Why write both Markdown and JSON reports? 🟡

<details>
<summary>👀 Show answer</summary>

Markdown is for **people** (readable on GitHub, in a ticket or chat). JSON is for **programs** (a dashboard, an alert rule, another script). Both come from the same data, so they never disagree.

</details>

---

### 17. What is an exit code and why does `main()` return one? 🟢

<details>
<summary>👀 Show answer</summary>

A number a program gives back when it ends: `0` means success, anything else means failure. `sys.exit(main(...))` passes it on, so a scheduler, a shell script or a CI pipeline can tell whether the run worked.

</details>

---

### 18. How would you run this tool on AWS? 🔴

<details>
<summary>👀 Show answer</summary>

Logs from CloudWatch Logs or S3; the code in a Lambda function triggered on a schedule (EventBridge) or by a CloudWatch alarm; settings in environment variables or SSM Parameter Store; the AI call to Amazon Bedrock using the Lambda's IAM role (no API key to store); the report posted to Slack or saved to S3. On Google Cloud: Cloud Logging, Cloud Run jobs, Secret Manager and Vertex AI.

</details>

---

### 19. How would you control AI cost in a tool like this? 🔴

<details>
<summary>👀 Show answer</summary>

Send summaries, not raw data; set a token budget and trim the prompt to fit; cache answers for identical prompts; use a smaller, cheaper model for routine runs; set a max output length; and only call the AI when there are new problems.

</details>

---

### 20. What would you improve before using this in production? 🔴

<details>
<summary>👀 Show answer</summary>

Use the `logging` module instead of `print`; add unit tests for `parse_line`, `normalize` and `redact`; stream very large files instead of keeping every entry in memory; make the log format configurable; add jitter to retries; and install the code as a package instead of editing `sys.path`.

</details>
