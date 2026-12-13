# Lesson 20 — Project #3: Multi-Cloud Backup Sync

🌐 **English** | [हिंदी](README.hi.md)

🎯 **Interview prep:** [Interview questions & answers](interview-questions.md) for this project

A GenAI app is only as good as its documents. In Phase 4 you'll build RAG apps that answer questions from a **knowledge base** — docs, prompts, FAQ data. That folder is precious, so in this project you'll build a tool that keeps it backed up in **three places with one command**:

- a **local folder** (works with no cloud at all)
- an **S3** bucket (AWS)
- a **Cloud Storage** bucket (Google Cloud)

Like `aws s3 sync` or `rclone`, it only uploads what's **new or changed** (it compares MD5 checksums), shows a **dry run by default**, and can optionally delete files you removed locally.

The real lesson is the **design**: the sync logic talks to one small `Storage` interface and **never imports boto3 or google-cloud-storage**. Each cloud is one class behind that interface. Adding a fourth cloud means writing one more class — nothing else changes.

> 💡 This is the last project of Phase 3. It uses everything from Lessons 10–19, so if something looks unfamiliar, the "From lesson" column below tells you where to look.

---

## What you'll practise

| Part of the project | Skill | From lesson |
|---|---|---|
| `Storage` interface + 3 implementations | inheritance, **abstract base classes**, `@property` | 15 (+ new) |
| `S3Storage`, `GCSStorage` | boto3 / google-cloud-storage, paginators, errors | 17–19 |
| scan the folder, MD5 of each file, skip `*.tmp` | `pathlib`, `hashlib`, `fnmatch`, reading in chunks | 10 |
| `config.yaml` with `${ENV_VARS}` | YAML, `os.path.expandvars`, validation | 11, 13 |
| plan → apply, one failing target doesn't stop the rest | dataclasses, custom exceptions, `try/except` | 12, 15 |
| tests without any cloud | `assert`, `tempfile`, a local implementation | new |
| dry run by default, `--apply`, exit codes | `sys.argv`, `sys.exit` | 16 |

---

## Setup

### 1. Run it with no cloud at all

```powershell
python -m pip install -r lesson-20-project-multicloud-sync\requirements.txt
python lesson-20-project-multicloud-sync\test_sync.py
python lesson-20-project-multicloud-sync\main.py
python lesson-20-project-multicloud-sync\main.py --apply
```

Only the `local-copy` target is enabled in [`config.yaml`](config.yaml), so this copies `sample_data/` into `output/local_backup/`.

### 2. Add AWS and Google Cloud

You need one bucket in each cloud. The easiest way is to reuse the lab buckets:

```powershell
python lesson-18-boto3-s3-ec2\01_buckets.py          # prints: Created bucket: learner-...
python lesson-19-google-cloud-python\02_buckets.py   # prints: Created bucket: learner-...

$env:SYNC_S3_BUCKET = "learner-5636e01d02aa"         # your names from above
$env:SYNC_GCS_BUCKET = "learner-b43ac6a9ee40"
```

Then in `config.yaml` set `enabled: true` for the `aws` and `gcp` targets. Credentials come from `aws login` (Lesson 17) and `gcloud auth application-default login` (Lesson 19) — **no secrets in the config**.

🧪 **Practice mode** works for everything: run `moto_server` and the Cloud Storage emulator, and set the variables from [Lesson 17](../lesson-17-aws-boto3-basics/README.md) and [Lesson 19](../lesson-19-google-cloud-python/README.md). All outputs below come from practice mode.

💰 **Cost:** a few KB in two buckets — practically $0. When you're done, run both clean-up scripts (Lessons 18 and 19).

---

## Project structure

```
lesson-20-project-multicloud-sync/
├── config.yaml          what to back up, and where (no secrets)
├── sample_data/         the "knowledge base": docs, prompts, FAQ (+ a .tmp file that is skipped)
│
├── storage_base.py      Step 1  the Storage interface (abstract class) + RemoteObject + StorageError
├── local_storage.py     Step 2  LocalStorage  - a folder
├── s3_storage.py        Step 2  S3Storage     - boto3
├── gcs_storage.py       Step 2  GCSStorage    - google-cloud-storage
├── config_loader.py     Step 3  config.yaml -> Config, ${ENV} values, checks
├── targets.py           Step 4  make_storage(): target in config -> the right Storage object
├── sync_engine.py       Step 5  scan -> plan -> apply
├── test_sync.py         Step 6  tests, no cloud needed
├── main.py              Step 7  dry run / --apply / --target / --config
└── solutions/           exercise solutions
```

```
            ┌──────────── main.py ────────────┐
config.yaml │  scan_folder → plan_sync → apply_plan  (sync_engine: knows NOTHING about clouds)
            └───────────────┬─────────────────┘
                            │ only uses the Storage interface
          ┌─────────────────┼──────────────────┐
     LocalStorage        S3Storage         GCSStorage
      (a folder)          (boto3)     (google-cloud-storage)
```

---

## Step 1: One interface — `storage_base.py`

▶️ Code: [`storage_base.py`](storage_base.py)

The sync logic needs exactly four things from any storage: **list** what's there, **upload**, **download**, **delete**. We write that down as a class:

```python
from abc import ABC, abstractmethod

class Storage(ABC):
    @property
    @abstractmethod
    def uri(self) -> str: ...

    @abstractmethod
    def list_objects(self) -> dict[str, RemoteObject]: ...

    @abstractmethod
    def upload(self, local_path: Path, key: str, content_type: str) -> None: ...

    @abstractmethod
    def download(self, key: str, local_path: Path) -> None: ...

    @abstractmethod
    def delete(self, key: str) -> None: ...
```

Two new tools, both extensions of Lesson 15:

| Tool | Meaning |
|---|---|
| `class Storage(ABC)` + `@abstractmethod` | an **abstract base class**: a contract. You can't create a `Storage` itself — only a subclass that writes **every** abstract method. Forget one, and Python tells you **which**, the moment you create the object |
| `@property` | a method you read **like an attribute**: `storage.uri`, not `storage.uri()` |

```
TypeError: Can't instantiate abstract class Half without an implementation for abstract methods 'delete', 'download', 'upload'
```

The other two pieces are a **common result type** and a **common error**:

```python
@dataclass
class RemoteObject:
    key: str
    size: int
    md5: str | None          # hex MD5, or None if the target can't tell us

class StorageError(Exception):
    """Any problem talking to a storage target, whatever the cloud."""
```

Every implementation converts its own errors (`ClientError`, `NotFound`…) into `StorageError`. So `main.py` catches **one** exception type, whatever the cloud.

---

## Step 2: Three implementations

▶️ Code: [`local_storage.py`](local_storage.py) · [`s3_storage.py`](s3_storage.py) · [`gcs_storage.py`](gcs_storage.py)

Each class translates the four operations into its own world:

| Operation | `LocalStorage` | `S3Storage` | `GCSStorage` |
|---|---|---|---|
| list | `rglob("*")` + `md5_of()` | `list_objects_v2` paginator | `list_blobs` |
| upload | `shutil.copy2` | `put_object` | `upload_from_filename` |
| download | `shutil.copy2` | `download_file` | `download_to_filename` |
| delete | `unlink(missing_ok=True)` | `delete_object` | `blob.delete()` (ignore `NotFound`) |
| errors → | `StorageError` | `ClientError`, `BotoCoreError` → `StorageError` | `GoogleAPICallError` → `StorageError` |

**The MD5 trick.** To know whether a file **changed**, we compare MD5 checksums. Downloading every file to check would be slow and costly — but both clouds already give us the MD5 **in the listing**, just in different forms:

```python
# S3: the ETag of a single-part upload IS the hex MD5 (with quotes around it)
etag = obj["ETag"].strip('"')
md5 = None if "-" in etag else etag          # multipart ETags look like "9b2c...-3": not an MD5

# Cloud Storage: MD5 in base64 -> convert to hex
md5 = base64.b64decode(blob.md5_hash).hex()
```

That's why `S3Storage.upload` uses `put_object` (always one part), not `upload_file` (which switches to multipart for files over 8 MB). When MD5 isn't available, the tool falls back to comparing **sizes**.

Locally, `md5_of()` reads the file in **1 MB pieces**, so a 5 GB file doesn't fill your memory:

```python
digest = hashlib.md5()
with open(path, "rb") as f:
    while chunk := f.read(1024 * 1024):      # := assigns AND tests: "while there is a chunk"
        digest.update(chunk)
```

---

## Step 3: Config with environment variables — `config_loader.py`

▶️ Code: [`config_loader.py`](config_loader.py)

```yaml
source_folder: sample_data
exclude: ["*.tmp", "*.bak", ".DS_Store", "__pycache__/*"]

targets:
  - name: aws
    provider: s3
    location: ${SYNC_S3_BUCKET}      # read from an environment variable
    prefix: knowledge-base/
    enabled: true
```

`os.path.expandvars("${SYNC_S3_BUCKET}")` replaces the variable with its value. **The same config file** works on your laptop, in CI and in production — only the environment differs. If the variable isn't set, `expandvars` leaves `${...}` unchanged, and the loader catches it:

```
Config error:
  - aws: location is empty or an environment variable is not set (${SYNC_S3_BUCKET})
```

As in Projects 1 and 2: paths are relative to the config file, all problems are collected and shown at once, and the result is a `Config` dataclass.

---

## Step 4: The factory — `targets.py`

▶️ Code: [`targets.py`](targets.py)

One function turns a line of config into the right object:

```python
def make_storage(target, base_folder) -> Storage:
    if target.provider == "local":
        from local_storage import LocalStorage
        return LocalStorage(base_folder / target.location, target.prefix, ...)
    if target.provider == "s3":
        from s3_storage import S3Storage
        return S3Storage(target.location, target.prefix)
    if target.provider == "gcs":
        from gcs_storage import GCSStorage
        return GCSStorage(target.location, target.prefix)
```

This is called a **factory**: it's the **only** place that knows which classes exist. The imports are inside the `if`s on purpose — someone who only uses Google Cloud doesn't even need boto3 installed.

---

## Step 5: Plan, then apply — `sync_engine.py`

▶️ Code: [`sync_engine.py`](sync_engine.py) · Run: `python lesson-20-project-multicloud-sync\sync_engine.py`

Syncing is split into three steps:

| Step | Function | Talks to a cloud? |
|---|---|---|
| 1. what do I have? | `scan_folder(folder, exclude)` → `{key: LocalFile}` | ❌ |
| 2. what should change? | `plan_sync(local, remote, delete_extra)` → `Plan` | ❌ **pure Python** |
| 3. do it | `apply_plan(storage, plan, local)` | ✅ |

```python
def plan_sync(local, remote, delete_extra) -> Plan:
    plan = Plan()
    for key, file in local.items():
        if key not in remote:
            plan.upload_new.append(key)
        elif is_same(file, remote[key]):
            plan.unchanged.append(key)
        else:
            plan.upload_changed.append(key)
    if delete_extra:
        plan.delete = sorted(set(remote) - set(local))      # set difference (Lesson 07)
    return plan
```

Separating **deciding** from **doing** gives you three things for free:

1. a **dry run**: make the plan, print it, stop;
2. **easy tests**: `plan_sync` only takes dicts, so you can test every case with no cloud and no files;
3. a place to add **safety checks** before anything is deleted (Exercise 5).

Keys always use `/` (`path.relative_to(folder).as_posix()`), even on Windows, so `docs\a.md` and `docs/a.md` are never treated as different files.

---

## Step 6: Tests — `test_sync.py`

▶️ Code: [`test_sync.py`](test_sync.py) · Run: `python lesson-20-project-multicloud-sync\test_sync.py`

Each test is a function that **asserts** what must be true; if an `assert` fails, Python raises `AssertionError` and you know exactly which promise broke:

```python
def test_full_sync_with_local_storage():
    with tempfile.TemporaryDirectory() as tmp:        # a throw-away folder, deleted afterwards
        ...
        apply_plan(storage, plan_sync(local, storage.list_objects(), False), local)
        second = plan_sync(local, storage.list_objects(), False)
        assert not second.has_changes()               # nothing changed -> nothing to do
```

```
PASS test_plan_decides_correctly
PASS test_missing_md5_falls_back_to_size
PASS test_full_sync_with_local_storage
PASS test_storage_contract
4 tests passed
```

`LocalStorage` is the hero here: because it follows the same interface, the **whole** sync — scan, plan, apply, re-plan — is tested in milliseconds with no account, no network and no cost. Real projects run tests like these on every commit (often with `pytest`, which finds and runs `test_*` functions automatically).

---

## Step 7: Putting it together — `main.py`

▶️ Code: [`main.py`](main.py)

| Command | What happens |
|---|---|
| `python ...\main.py` | **dry run**: shows the plan for every enabled target, changes nothing |
| `python ...\main.py --apply` | really uploads (and deletes, if `delete_extra: true`) |
| `python ...\main.py --target aws` | only one target |
| `python ...\main.py --config other.yaml` | another config file |

**Dry run by default** is a habit worth copying for every tool that changes or deletes things: the dangerous action needs an explicit flag.

Each target is handled inside its own `try`: if Google Cloud is down, the local and S3 backups still happen, the failure is reported, and the exit code is `1` so a scheduler or CI job notices. A JSON report is saved to `output/sync-report.json`.

Dry run, all three targets:

```
== Multi-cloud sync (DRY RUN - nothing will change) ==
Source : sample_data/ - 4 files, 557 bytes (excluding ['*.tmp', '*.bak', '.DS_Store', '__pycache__/*'])

[local-copy] local:output/local_backup/knowledge-base/
  new 4, changed 0, unchanged 0, delete 0  (planned, 0.0s)
  + data/faq.json
  + docs/aws-bedrock-notes.md
  + docs/vertex-ai-notes.md
  + prompts/system.txt

[aws] s3://learner-5636e01d02aa/knowledge-base/
  new 4, changed 0, unchanged 0, delete 0  (planned, 0.2s)
  ...

[gcp] gs://learner-b43ac6a9ee40/knowledge-base/
  new 4, changed 0, unchanged 0, delete 0  (planned, 0.2s)
  ...

Dry run only. Run again with --apply to make these changes.
Report : output/sync-report.json
```

After `--apply`, running again finds nothing to do. Then edit one file, delete another, and set `delete_extra: true`:

```
[local-copy] local:output/local_backup/knowledge-base/
  new 0, changed 1, unchanged 2, delete 1  (applied, 0.0s)
  ~ docs/aws-bedrock-notes.md
  - prompts/system.txt
[aws] s3://learner-5636e01d02aa/knowledge-base/
  new 0, changed 1, unchanged 2, delete 1  (applied, 0.4s)
  ~ docs/aws-bedrock-notes.md
  - prompts/system.txt
```

And when one cloud fails, the others still run:

```
[aws] s3://learner-5636e01d02aa/knowledge-base/
  new 0, changed 0, unchanged 4, delete 0  (planned, 0.4s)
[gcp] FAILED: gs://learner-does-not-exist/knowledge-base/: 404 GET ...
```

### 🌍 Where is this used in real projects?

| This project | In the real world |
|---|---|
| the `Storage` interface | the **adapter** pattern (also called "ports and adapters"): business logic + swappable adapters for each cloud/database |
| MD5 / ETag comparison | `aws s3 sync`, `gcloud storage rsync` and `rclone` work on the same idea (size, time and/or checksum) |
| dry run + `--apply` | `terraform plan` / `terraform apply`, `kubectl --dry-run` |
| one target fails, others continue | backup jobs that must not lose everything because one region is down |
| `${ENV}` in config | 12-factor apps: the same build everywhere, settings from the environment |
| `LocalStorage` for tests | "fakes" in test suites, so CI runs without cloud accounts |
| multi-cloud copies | disaster recovery, avoiding lock-in, data residency rules |
| GenAI | keeping RAG source documents in sync with the bucket your vector index is built from (Phase 4) |

---

## ⚠️ Common mistakes

### 1. A subclass that forgets a method
```
TypeError: Can't instantiate abstract class Half without an implementation for abstract methods 'delete', 'download', 'upload'
```
✅ That's the ABC doing its job — early, with a list of what's missing. Write all the methods.

### 2. Calling a property like a method
```python
❌ print(storage.uri())
```
```
TypeError: 'str' object is not callable
```
✅ `storage.uri` — a `@property` is read like an attribute.

### 3. An environment variable that isn't set
```
Config error:
  - aws: location is empty or an environment variable is not set (${SYNC_S3_BUCKET})
```
✅ `$env:SYNC_S3_BUCKET = "learner-..."` in the **same** PowerShell window you run the script from. Variables don't carry over to new windows.

### 4. Treating every ETag as an MD5 🔴 (no error, re-uploads every time!)
Files uploaded in several parts (e.g. `upload_file` for big files) get an ETag like `9b2cf5…-3`. It never matches the local MD5, so the file looks "changed" on every run.
✅ Detect the `-` and fall back to size (as `S3Storage` does), or upload with `put_object`.

### 5. Comparing base64 with hex 🔴 (no error, everything looks changed!)
Cloud Storage's `md5_hash` is base64 (`XUFAKrxLKna5cZ2REBfFkg==`), `hashlib` gives hex (`5d41402abc4b2a76b9719d911017c592`) — the same MD5, written differently.
✅ `base64.b64decode(blob.md5_hash).hex()`.

### 6. Windows backslashes in keys 🔴 (no error, duplicate files!)
```python
❌ key = str(path.relative_to(folder))        # "docs\\a.md" on Windows
```
✅ `path.relative_to(folder).as_posix()` → `"docs/a.md"` everywhere.

### 7. `delete_extra` with the wrong source folder 🔴 (no error, backup wiped!)
If the source folder is empty or wrong, "delete what isn't local" means **delete everything**.
✅ Dry run first, and add a guard that refuses big deletes (Exercise 5). Turn on **bucket versioning** for important backups, so deleted files can be recovered.

### 8. Catching `Exception` inside the implementations 🔴 (no error, bugs hidden!)
✅ Convert only the **cloud** errors you expect (`ClientError`, `GoogleAPICallError`) into `StorageError`. A typo in your own code should still crash loudly.

---

## Quick recap

| Idea | In this project |
|---|---|
| Program to an interface | `sync_engine` only knows `Storage`, never boto3 or google-cloud-storage |
| Abstract base class | `class Storage(ABC)` + `@abstractmethod` — a contract Python enforces |
| `@property` | `storage.uri` without `()` |
| One error type for callers | every implementation raises `StorageError` |
| Factory | `make_storage(target)` picks the class from the config |
| Compare without downloading | MD5 from the listing: S3 ETag (hex), GCS `md5_hash` (base64 → hex) |
| Big files, small memory | `md5_of()` reads 1 MB at a time |
| Config from the environment | `os.path.expandvars("${SYNC_S3_BUCKET}")` |
| Plan, then apply | pure `plan_sync()` → dry run, tests, safety checks |
| Tests without a cloud | `LocalStorage` + `tempfile` + `assert` |
| Safe by default | dry run unless `--apply`; never delete unless `delete_extra: true` |
| Partial failure | each target in its own `try`; exit code `1` if any failed |

---

## 🏋️ Exercises — extend the project

The solutions import the project's modules through `solutions/_setup.py`. Exercises 3 and 4 accept `--config other.yaml`.

### Exercise 1 — What will be backed up? 🟢 Easy
Create `ex1_scan_summary.py`: use `load_config` and `scan_folder` to print the number of files and bytes **per file type**, and list the files that the `exclude` rules skip:
```
TYPE     FILES   BYTES
.json        1     194
.md          2     286
.txt         1      77
TOTAL        4     557
Excluded: ['docs/draft.tmp']
```
✅ Solution: [`solutions/ex1_scan_summary.py`](solutions/ex1_scan_summary.py)

### Exercise 2 — A Markdown sync report 🟢 Easy
Create `ex2_report_markdown.py`: read `output/sync-report.json` (written by `main.py`) and write `output/sync-report.md` with a table — target, status, new, changed, deleted, unchanged, bytes uploaded — and a "Failures" section if any target failed:
```
# Sync report - 2026-12-13T17:14:57+00:00

Mode: **applied**

| Target | Status | New | Changed | Deleted | Unchanged | Uploaded |
|---|---|---:|---:|---:|---:|---:|
| local-copy | applied | 0 | 0 | 0 | 4 | 0 B |
```
✅ Solution: [`solutions/ex2_report_markdown.py`](solutions/ex2_report_markdown.py)

### Exercise 3 — Restore and verify 🟡 Medium
A backup you've never restored is just a hope. Create `ex3_restore.py [target-name]`: download every object from a target into `output/restore/<target>/`, then check each source file's **MD5** against the restored copy:
```
Restored 4 file(s) from gs://learner-b43ac6a9ee40/knowledge-base/ to output/restore/gcp/
Verify: all files match the source (MD5)
```
💡 It only uses `storage.list_objects()` and `storage.download()` — so it works for **every** target, including ones that don't exist yet.

✅ Solution: [`solutions/ex3_restore.py`](solutions/ex3_restore.py)

### Exercise 4 — Are two backups identical? 🟡 Medium
Create `ex4_compare_targets.py A B`: list both targets and print the keys only in A, only in B, and in both but **different** (size or MD5):
```
A: s3://learner-5636e01d02aa/knowledge-base/ (5 objects)
B: gs://learner-b43ac6a9ee40/knowledge-base/ (4 objects)
Only in A : ['docs/extra.md']
Only in B : -
Different : -
NOT identical
```
💡 Comparing S3 with Cloud Storage works because both MD5s were turned into **hex** in Step 2.

✅ Solution: [`solutions/ex4_compare_targets.py`](solutions/ex4_compare_targets.py)

### Exercise 5 — A guard against wiping the backup 🔴 Hard
Create `ex5_delete_guard.py` with `check_plan(plan, remote_count, local_count, max_delete_ratio=0.5)` that raises a `SafetyError` when:
- the source is **empty** but the plan deletes something (probably the wrong folder), or
- the plan would delete more than `max_delete_ratio` of the remote files.

Test it offline with `LocalStorage` and temporary folders:
```
1) first backup          -> OK: +4 ~0 -0
2) one file removed      -> OK: +0 ~0 -1
3) wrong (empty) folder  -> BLOCKED: source is EMPTY but the plan deletes 3 file(s) - wrong folder?
4) most files removed    -> BLOCKED: plan deletes 2 of 3 remote files (more than 50%) - refusing
Backup still has 3 file(s)
```
💡 This only works because planning and applying are separate — the guard checks the plan **before** anything is deleted.

✅ Solution: [`solutions/ex5_delete_guard.py`](solutions/ex5_delete_guard.py)

---

## 🎉 Phase 3 complete!

You can now set up AWS and Google Cloud safely, use boto3 and the Google Cloud libraries, create and clean up real resources, and design a tool that works across clouds behind one interface — with tests that need no cloud at all.

🧹 Clean up: `python lesson-18-boto3-s3-ec2\06_cleanup.py` and `python lesson-19-google-cloud-python\06_cleanup.py`.

➡️ **Next:** Phase 4 — **GenAI on the cloud**: calling foundation models with **Amazon Bedrock** and **Vertex AI**.
