# Lesson 20 — Interview Questions & Answers

🌐 **English** | [हिंदी](interview-questions.hi.md) · ⬅️ [Back to project](README.md)

Levels: 🟢 Basic · 🟡 Intermediate · 🔴 Tricky

---

### 1. Walk me through how this sync tool works. 🟢

<details>
<summary>👀 Show answer</summary>

It loads `config.yaml` (with `${ENV}` values), scans the source folder (skipping excluded patterns) and computes an MD5 per file. For each enabled target it lists the remote objects, builds a plan (new, changed, unchanged, delete), and — only with `--apply` — uploads and deletes. Each target is independent, results go to a JSON report, and the exit code is 1 if any target failed.

</details>

---

### 2. Why put all clouds behind one `Storage` interface? 🟢

<details>
<summary>👀 Show answer</summary>

The sync logic depends only on four operations (list, upload, download, delete), not on any SDK. That makes it easy to add a new cloud (one class), to test without a cloud (`LocalStorage`), and to change one implementation without touching the rest. It's the adapter / "ports and adapters" pattern.

</details>

---

### 3. What is an abstract base class, and what does `@abstractmethod` give you? 🟡

<details>
<summary>👀 Show answer</summary>

A class (subclass of `abc.ABC`) that defines a contract but can't be instantiated itself. Methods marked `@abstractmethod` must be implemented by every subclass; otherwise creating the object raises `TypeError` listing the missing methods — the mistake is caught immediately, not halfway through a backup.

</details>

---

### 4. What does `@property` do? 🟢

<details>
<summary>👀 Show answer</summary>

It lets a method be read like an attribute: `storage.uri` instead of `storage.uri()`. Useful for values computed from other attributes. Calling it with `()` gives `TypeError: 'str' object is not callable`.

</details>

---

### 5. Why convert cloud-specific errors into one `StorageError`? 🟡

<details>
<summary>👀 Show answer</summary>

So callers handle **one** exception type whatever the cloud — `main.py` doesn't need to know about `ClientError` or `NotFound`. The original is kept with `raise ... from error` for debugging. Only expected cloud errors are converted; programming bugs still crash.

</details>

---

### 6. How does the tool know a file changed without downloading it? 🟡

<details>
<summary>👀 Show answer</summary>

It compares size and MD5. Locally it hashes the file; remotely, both clouds return an MD5 in the listing: S3's ETag (hex, for single-part uploads) and Cloud Storage's `md5_hash` (base64, converted to hex). If no MD5 is available, it falls back to size.

</details>

---

### 7. When is an S3 ETag not an MD5? 🔴

<details>
<summary>👀 Show answer</summary>

For multipart uploads the ETag is an MD5 of the part MD5s plus `-N` (number of parts), and with some server-side encryption (SSE-KMS) it isn't the content MD5 either. Detect the `-`, fall back to size, or store your own checksum (S3 also supports SHA-256/CRC checksums on upload).

</details>

---

### 8. Why compute the MD5 in 1 MB chunks? 🟡

<details>
<summary>👀 Show answer</summary>

Reading a whole file with `read()` loads it all into memory — a 10 GB file would need 10 GB of RAM. Feeding the hash 1 MB at a time keeps memory use tiny and works for any file size.

</details>

---

### 9. Why separate planning from applying? 🟢

<details>
<summary>👀 Show answer</summary>

`plan_sync` is a pure function: dicts in, a `Plan` out, no cloud calls. That gives a free dry run, makes every case easy to test, and gives a place for safety checks before anything is deleted. Same idea as `terraform plan` / `apply`.

</details>

---

### 10. Why is dry run the default? 🟢

<details>
<summary>👀 Show answer</summary>

Tools that change or delete data should make the dangerous action explicit. A default dry run shows exactly what would happen; you add `--apply` only when you agree. It prevents accidents from a wrong folder, target or config.

</details>

---

### 11. How do you protect a backup from an accidental mass delete? 🔴

<details>
<summary>👀 Show answer</summary>

Never delete unless asked (`delete_extra: false` by default); dry run first; a guard that refuses when the source is empty or the plan deletes more than X% of remote files; bucket versioning or soft delete so files can be recovered; and least-privilege credentials without delete permission for routine runs.

</details>

---

### 12. What is the factory in this project and why use one? 🟡

<details>
<summary>👀 Show answer</summary>

`make_storage(target)` reads the provider from the config and returns the right `Storage` subclass. It's the only place that knows which classes exist, and it imports each SDK only when needed — so a GCS-only setup doesn't need boto3.

</details>

---

### 13. Why use `${ENV_VARS}` in the config? 🟢

<details>
<summary>👀 Show answer</summary>

The same config file works in every environment; only the environment variables differ (laptop, CI, production). Bucket names and other environment-specific values stay out of the code and out of git, following the 12-factor app idea.

</details>

---

### 14. How do you test cloud code without a cloud? 🟡

<details>
<summary>👀 Show answer</summary>

Several layers: pure functions like `plan_sync` tested with plain dicts; a fake/local implementation of the same interface (`LocalStorage`) to test the full flow; emulators like moto and the Cloud Storage emulator for SDK code; and a few end-to-end checks against a real sandbox account.

</details>

---

### 15. Why should one failing target not stop the others? 🟢

<details>
<summary>👀 Show answer</summary>

Backups to different clouds are independent. If Google Cloud is down, the S3 and local copies should still be made. Each target runs in its own `try`; failures are reported and the exit code is non-zero so monitoring notices.

</details>

---

### 16. Why must object keys always use `/`? 🟡

<details>
<summary>👀 Show answer</summary>

Object storage keys are strings and S3/GCS use `/` as the folder separator. On Windows `str(path)` gives `docs\a.md`, which would create a different object than `docs/a.md` and break comparisons. `Path.as_posix()` gives `/` on every OS.

</details>

---

### 17. How would you make this tool faster for thousands of files? 🔴

<details>
<summary>👀 Show answer</summary>

Upload in parallel with a thread pool (`concurrent.futures.ThreadPoolExecutor`), since uploads mostly wait on the network; reuse clients; cache local hashes keyed by size and modification time so unchanged files aren't re-hashed; and use multipart/resumable uploads for big files (with a checksum strategy that still works).

</details>

---

### 18. What would you add to run this in production? 🟡

<details>
<summary>👀 Show answer</summary>

Run it on a schedule (cron, Cloud Scheduler, EventBridge) with a role/service account instead of user login; structured logging; alerts on non-zero exit codes; bucket versioning and lifecycle rules; a delete guard; retries are already in the SDK clients; and a periodic restore test.

</details>

---

### 19. Why back up to two clouds at all? 🔴

<details>
<summary>👀 Show answer</summary>

Protection against a provider-wide outage, account lockout or accidental deletion in one account; easier migration and less lock-in; and sometimes rules that require copies in specific places. The cost is extra storage and keeping both in sync — which is what this tool automates.

</details>

---

### 20. How does this project connect to GenAI? 🟢

<details>
<summary>👀 Show answer</summary>

RAG apps answer from a knowledge base of documents. Those documents usually live in a bucket that a vector index is built from (Bedrock Knowledge Bases read from S3, Vertex AI RAG reads from Cloud Storage). Keeping that bucket in sync with your source folder — and backed up — is exactly this tool.

</details>
