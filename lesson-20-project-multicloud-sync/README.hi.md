# Lesson 20 — Project #3: Multi-Cloud Backup Sync

🌐 [English](README.md) | **हिंदी**

🎯 **Interview prep:** इस project के [Interview questions & answers](interview-questions.hi.md)

GenAI app उतना ही अच्छा होता है जितने उसके documents। Phase 4 में आप RAG apps बनाएँगे जो एक **knowledge base** — docs, prompts, FAQ data — से सवालों के जवाब देते हैं। वो folder कीमती है, इसलिए इस project में आप एक tool बनाएँगे जो उसे **एक command से तीन जगह** backed up रखता है:

- एक **local folder** (बिना किसी cloud के चलता है)
- एक **S3** bucket (AWS)
- एक **Cloud Storage** bucket (Google Cloud)

`aws s3 sync` या `rclone` की तरह, यह सिर्फ़ वही upload करता है जो **नया या changed** है (MD5 checksums compare करके), **default रूप से dry run** दिखाता है, और चाहो तो local में हटाई गई files delete भी कर सकता है।

असली lesson **design** है: sync logic एक छोटे `Storage` interface से बात करता है और **कभी boto3 या google-cloud-storage import नहीं करता**। हर cloud उस interface के पीछे एक class है। चौथा cloud add करना मतलब एक और class लिखना — बाकी कुछ नहीं बदलता।

> 💡 यह Phase 3 का आख़िरी project है। यह Lessons 10–19 का सब कुछ use करता है, इसलिए कुछ unfamiliar लगे, तो नीचे का "Lesson" column बताता है कहाँ देखना है।

---

## आप क्या practise करेंगे

| Project का हिस्सा | Skill | Lesson |
|---|---|---|
| `Storage` interface + 3 implementations | inheritance, **abstract base classes**, `@property` | 15 (+ नया) |
| `S3Storage`, `GCSStorage` | boto3 / google-cloud-storage, paginators, errors | 17–19 |
| folder scan, हर file का MD5, `*.tmp` skip | `pathlib`, `hashlib`, `fnmatch`, chunks में read | 10 |
| `${ENV_VARS}` वाला `config.yaml` | YAML, `os.path.expandvars`, validation | 11, 13 |
| plan → apply, एक target fail हो तो बाकी नहीं रुकते | dataclasses, custom exceptions, `try/except` | 12, 15 |
| बिना cloud के tests | `assert`, `tempfile`, एक local implementation | नया |
| default dry run, `--apply`, exit codes | `sys.argv`, `sys.exit` | 16 |

---

## Setup

### 1. बिना किसी cloud के run करो

```powershell
python -m pip install -r lesson-20-project-multicloud-sync\requirements.txt
python lesson-20-project-multicloud-sync\test_sync.py
python lesson-20-project-multicloud-sync\main.py
python lesson-20-project-multicloud-sync\main.py --apply
```

[`config.yaml`](config.yaml) में सिर्फ़ `local-copy` target enabled है, इसलिए यह `sample_data/` को `output/local_backup/` में copy करता है।

### 2. AWS और Google Cloud add करो

हर cloud में एक bucket चाहिए। सबसे आसान है lab buckets reuse करना:

```powershell
python lesson-18-boto3-s3-ec2\01_buckets.py          # print करता है: Created bucket: learner-...
python lesson-19-google-cloud-python\02_buckets.py   # print करता है: Created bucket: learner-...

$env:SYNC_S3_BUCKET = "learner-5636e01d02aa"         # ऊपर वाले आपके names
$env:SYNC_GCS_BUCKET = "learner-b43ac6a9ee40"
```

फिर `config.yaml` में `aws` और `gcp` targets के लिए `enabled: true` set करो। Credentials `aws login` (Lesson 17) और `gcloud auth application-default login` (Lesson 19) से आते हैं — **config में कोई secrets नहीं**।

🧪 **Practice mode** सब कुछ के लिए चलता है: `moto_server` और Cloud Storage emulator चलाओ, और [Lesson 17](../lesson-17-aws-boto3-basics/README.hi.md) और [Lesson 19](../lesson-19-google-cloud-python/README.hi.md) वाले variables set करो। नीचे के सारे outputs practice mode के हैं।

💰 **Cost:** दो buckets में कुछ KB — practically $0। काम खत्म होने पर दोनों clean-up scripts चलाओ (Lessons 18 और 19)।

---

## Project structure

```
lesson-20-project-multicloud-sync/
├── config.yaml          क्या backup करना है, और कहाँ (कोई secrets नहीं)
├── sample_data/         "knowledge base": docs, prompts, FAQ (+ एक .tmp file जो skip होती है)
│
├── storage_base.py      Step 1  Storage interface (abstract class) + RemoteObject + StorageError
├── local_storage.py     Step 2  LocalStorage  - एक folder
├── s3_storage.py        Step 2  S3Storage     - boto3
├── gcs_storage.py       Step 2  GCSStorage    - google-cloud-storage
├── config_loader.py     Step 3  config.yaml -> Config, ${ENV} values, checks
├── targets.py           Step 4  make_storage(): config का target -> सही Storage object
├── sync_engine.py       Step 5  scan -> plan -> apply
├── test_sync.py         Step 6  tests, कोई cloud नहीं चाहिए
├── main.py              Step 7  dry run / --apply / --target / --config
└── solutions/           exercise solutions
```

```
            ┌──────────── main.py ────────────┐
config.yaml │  scan_folder → plan_sync → apply_plan  (sync_engine: clouds के बारे में कुछ नहीं जानता)
            └───────────────┬─────────────────┘
                            │ सिर्फ़ Storage interface use करता है
          ┌─────────────────┼──────────────────┐
     LocalStorage        S3Storage         GCSStorage
      (एक folder)         (boto3)     (google-cloud-storage)
```

---

## Step 1: एक interface — `storage_base.py`

▶️ Code: [`storage_base.py`](storage_base.py)

Sync logic को किसी भी storage से exactly चार चीज़ें चाहिए: वहाँ क्या है उसकी **list**, **upload**, **download**, **delete**। हम इसे एक class के रूप में लिखते हैं:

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

दो नए tools, दोनों Lesson 15 के extensions:

| Tool | मतलब |
|---|---|
| `class Storage(ABC)` + `@abstractmethod` | एक **abstract base class**: एक contract। `Storage` खुद नहीं बना सकते — सिर्फ़ ऐसी subclass जो **हर** abstract method लिखे। एक भी भूले, तो object बनाते ही Python बताता है **कौन सा** |
| `@property` | एक method जिसे **attribute की तरह** पढ़ते हैं: `storage.uri`, `storage.uri()` नहीं |

```
TypeError: Can't instantiate abstract class Half without an implementation for abstract methods 'delete', 'download', 'upload'
```

बाकी दो pieces हैं एक **common result type** और एक **common error**:

```python
@dataclass
class RemoteObject:
    key: str
    size: int
    md5: str | None          # hex MD5, या None अगर target नहीं बता सकता

class StorageError(Exception):
    """किसी भी storage target से बात करने में problem, cloud कोई भी हो।"""
```

हर implementation अपने errors (`ClientError`, `NotFound`…) को `StorageError` में बदलती है। इसलिए `main.py` **एक** exception type catch करता है, cloud कोई भी हो।

---

## Step 2: तीन implementations

▶️ Code: [`local_storage.py`](local_storage.py) · [`s3_storage.py`](s3_storage.py) · [`gcs_storage.py`](gcs_storage.py)

हर class चारों operations को अपनी दुनिया में translate करती है:

| Operation | `LocalStorage` | `S3Storage` | `GCSStorage` |
|---|---|---|---|
| list | `rglob("*")` + `md5_of()` | `list_objects_v2` paginator | `list_blobs` |
| upload | `shutil.copy2` | `put_object` | `upload_from_filename` |
| download | `shutil.copy2` | `download_file` | `download_to_filename` |
| delete | `unlink(missing_ok=True)` | `delete_object` | `blob.delete()` (`NotFound` ignore) |
| errors → | `StorageError` | `ClientError`, `BotoCoreError` → `StorageError` | `GoogleAPICallError` → `StorageError` |

**MD5 trick।** File **बदली** या नहीं, यह जानने के लिए हम MD5 checksums compare करते हैं। Check करने के लिए हर file download करना slow और महँगा होता — पर दोनों clouds **listing में ही** MD5 दे देते हैं, बस अलग forms में:

```python
# S3: single-part upload का ETag ही hex MD5 है (quotes के साथ)
etag = obj["ETag"].strip('"')
md5 = None if "-" in etag else etag          # multipart ETags "9b2c...-3" जैसे दिखते हैं: MD5 नहीं

# Cloud Storage: base64 में MD5 -> hex में बदलो
md5 = base64.b64decode(blob.md5_hash).hex()
```

इसीलिए `S3Storage.upload` `put_object` (हमेशा एक part) use करता है, `upload_file` नहीं (जो 8 MB से बड़ी files के लिए multipart पर switch करता है)। MD5 न मिले, तो tool **sizes** compare करने पर आ जाता है।

Locally, `md5_of()` file को **1 MB के pieces** में पढ़ता है, ताकि 5 GB की file आपकी memory न भर दे:

```python
digest = hashlib.md5()
with open(path, "rb") as f:
    while chunk := f.read(1024 * 1024):      # := assign भी करता है और test भी: "जब तक chunk है"
        digest.update(chunk)
```

---

## Step 3: Environment variables वाला config — `config_loader.py`

▶️ Code: [`config_loader.py`](config_loader.py)

```yaml
source_folder: sample_data
exclude: ["*.tmp", "*.bak", ".DS_Store", "__pycache__/*"]

targets:
  - name: aws
    provider: s3
    location: ${SYNC_S3_BUCKET}      # environment variable से पढ़ा जाता है
    prefix: knowledge-base/
    enabled: true
```

`os.path.expandvars("${SYNC_S3_BUCKET}")` variable को उसकी value से replace करता है। **Same config file** आपके laptop, CI और production में चलती है — सिर्फ़ environment अलग होता है। Variable set न हो, तो `expandvars` `${...}` को वैसे ही छोड़ देता है, और loader उसे पकड़ लेता है:

```
Config error:
  - aws: location is empty or an environment variable is not set (${SYNC_S3_BUCKET})
```

Projects 1 और 2 की तरह: paths config file के relative हैं, सारी problems collect होकर एक साथ दिखती हैं, और result एक `Config` dataclass है।

---

## Step 4: Factory — `targets.py`

▶️ Code: [`targets.py`](targets.py)

एक function config की एक line को सही object में बदलता है:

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

इसे **factory** कहते हैं: यह **अकेली** जगह है जो जानती है कि कौन सी classes exist करती हैं। Imports जानबूझकर `if`s के अंदर हैं — जो सिर्फ़ Google Cloud use करता है, उसे boto3 install भी नहीं करना पड़ता।

---

## Step 5: पहले plan, फिर apply — `sync_engine.py`

▶️ Code: [`sync_engine.py`](sync_engine.py) · Run: `python lesson-20-project-multicloud-sync\sync_engine.py`

Syncing तीन steps में बँटा है:

| Step | Function | Cloud से बात? |
|---|---|---|
| 1. मेरे पास क्या है? | `scan_folder(folder, exclude)` → `{key: LocalFile}` | ❌ |
| 2. क्या बदलना चाहिए? | `plan_sync(local, remote, delete_extra)` → `Plan` | ❌ **pure Python** |
| 3. करो | `apply_plan(storage, plan, local)` | ✅ |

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

**तय करना** और **करना** अलग रखने से तीन चीज़ें free में मिलती हैं:

1. **dry run**: plan बनाओ, print करो, रुक जाओ;
2. **आसान tests**: `plan_sync` सिर्फ़ dicts लेता है, इसलिए हर case बिना cloud और बिना files के test कर सकते हो;
3. कुछ भी delete होने से पहले **safety checks** add करने की जगह (Exercise 5)।

Keys में हमेशा `/` होता है (`path.relative_to(folder).as_posix()`), Windows पर भी, ताकि `docs\a.md` और `docs/a.md` कभी अलग files न माने जाएँ।

---

## Step 6: Tests — `test_sync.py`

▶️ Code: [`test_sync.py`](test_sync.py) · Run: `python lesson-20-project-multicloud-sync\test_sync.py`

हर test एक function है जो **assert** करता है कि क्या सच होना चाहिए; कोई `assert` fail हो, तो Python `AssertionError` raise करता है और आपको exactly पता चलता है कि कौन सा promise टूटा:

```python
def test_full_sync_with_local_storage():
    with tempfile.TemporaryDirectory() as tmp:        # एक throw-away folder, बाद में delete
        ...
        apply_plan(storage, plan_sync(local, storage.list_objects(), False), local)
        second = plan_sync(local, storage.list_objects(), False)
        assert not second.has_changes()               # कुछ नहीं बदला -> कुछ नहीं करना
```

```
PASS test_plan_decides_correctly
PASS test_missing_md5_falls_back_to_size
PASS test_full_sync_with_local_storage
PASS test_storage_contract
4 tests passed
```

यहाँ hero `LocalStorage` है: same interface follow करने की वजह से **पूरा** sync — scan, plan, apply, फिर से plan — बिना account, बिना network और बिना cost के milliseconds में test होता है। Real projects ऐसे tests हर commit पर चलाते हैं (अक्सर `pytest` से, जो `test_*` functions automatically ढूँढकर चलाता है)।

---

## Step 7: सब जोड़ना — `main.py`

▶️ Code: [`main.py`](main.py)

| Command | क्या होता है |
|---|---|
| `python ...\main.py` | **dry run**: हर enabled target का plan दिखाता है, कुछ नहीं बदलता |
| `python ...\main.py --apply` | सच में upload करता है (और `delete_extra: true` हो तो delete) |
| `python ...\main.py --target aws` | सिर्फ़ एक target |
| `python ...\main.py --config other.yaml` | दूसरी config file |

**Default रूप से dry run** — चीज़ें बदलने या delete करने वाले हर tool के लिए copy करने लायक habit: खतरनाक action के लिए explicit flag चाहिए।

हर target अपने `try` के अंदर handle होता है: Google Cloud down हो, तो भी local और S3 backups होते हैं, failure report होता है, और exit code `1` होता है ताकि scheduler या CI job को पता चले। एक JSON report `output/sync-report.json` में save होती है।

Dry run, तीनों targets:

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

`--apply` के बाद फिर run करने पर कुछ करने को नहीं मिलता। फिर एक file edit करो, दूसरी delete करो, और `delete_extra: true` set करो:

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

और जब एक cloud fail होता है, बाकी फिर भी चलते हैं:

```
[aws] s3://learner-5636e01d02aa/knowledge-base/
  new 0, changed 0, unchanged 4, delete 0  (planned, 0.4s)
[gcp] FAILED: gs://learner-does-not-exist/knowledge-base/: 404 GET ...
```

### 🌍 Real projects में यह कहाँ use होता है?

| यह project | Real world में |
|---|---|
| `Storage` interface | **adapter** pattern ("ports and adapters" भी कहते हैं): business logic + हर cloud/database के लिए बदले जा सकने वाले adapters |
| MD5 / ETag comparison | `aws s3 sync`, `gcloud storage rsync` और `rclone` इसी idea पर काम करते हैं (size, time और/या checksum) |
| dry run + `--apply` | `terraform plan` / `terraform apply`, `kubectl --dry-run` |
| एक target fail, बाकी चलते रहें | backup jobs जो एक region down होने से सब कुछ नहीं खो सकते |
| config में `${ENV}` | 12-factor apps: हर जगह same build, settings environment से |
| tests के लिए `LocalStorage` | test suites में "fakes", ताकि CI बिना cloud accounts के चले |
| multi-cloud copies | disaster recovery, lock-in से बचना, data residency rules |
| GenAI | RAG source documents को उस bucket के साथ sync रखना जिससे आपका vector index बनता है (Phase 4) |

---

## ⚠️ Common mistakes

### 1. Subclass जो कोई method भूल जाए
```
TypeError: Can't instantiate abstract class Half without an implementation for abstract methods 'delete', 'download', 'upload'
```
✅ यह ABC का काम करना है — जल्दी, और missing चीज़ों की list के साथ। सारे methods लिखो।

### 2. Property को method की तरह call करना
```python
❌ print(storage.uri())
```
```
TypeError: 'str' object is not callable
```
✅ `storage.uri` — `@property` attribute की तरह पढ़ी जाती है।

### 3. Environment variable set नहीं
```
Config error:
  - aws: location is empty or an environment variable is not set (${SYNC_S3_BUCKET})
```
✅ `$env:SYNC_S3_BUCKET = "learner-..."` उसी PowerShell window में जहाँ से script run करते हो। Variables नई windows में नहीं जाते।

### 4. हर ETag को MD5 मानना 🔴 (error नहीं, हर बार re-upload!)
कई parts में upload हुई files (जैसे बड़ी files के लिए `upload_file`) का ETag `9b2cf5…-3` जैसा होता है। यह local MD5 से कभी match नहीं करता, इसलिए file हर run में "changed" दिखती है।
✅ `-` detect करके size पर fallback करो (जैसे `S3Storage` करता है), या `put_object` से upload करो।

### 5. base64 को hex से compare करना 🔴 (error नहीं, सब कुछ changed दिखता है!)
Cloud Storage का `md5_hash` base64 है (`XUFAKrxLKna5cZ2REBfFkg==`), `hashlib` hex देता है (`5d41402abc4b2a76b9719d911017c592`) — same MD5, अलग तरह से लिखा।
✅ `base64.b64decode(blob.md5_hash).hex()`।

### 6. Keys में Windows backslashes 🔴 (error नहीं, duplicate files!)
```python
❌ key = str(path.relative_to(folder))        # Windows पर "docs\\a.md"
```
✅ `path.relative_to(folder).as_posix()` → हर जगह `"docs/a.md"`।

### 7. गलत source folder के साथ `delete_extra` 🔴 (error नहीं, backup साफ़!)
Source folder empty या गलत हो, तो "जो local नहीं है उसे delete करो" मतलब **सब कुछ delete करो**।
✅ पहले dry run, और बड़े deletes मना करने वाला guard add करो (Exercise 5)। Important backups के लिए **bucket versioning** on करो, ताकि deleted files वापस मिल सकें।

### 8. Implementations के अंदर `Exception` catch करना 🔴 (error नहीं, bugs छुप जाते हैं!)
✅ सिर्फ़ उन **cloud** errors को `StorageError` में बदलो जिनकी उम्मीद है (`ClientError`, `GoogleAPICallError`)। आपके अपने code का typo अब भी खुलकर crash होना चाहिए।

---

## Quick recap

| Idea | इस project में |
|---|---|
| Interface के against program करो | `sync_engine` सिर्फ़ `Storage` जानता है, कभी boto3 या google-cloud-storage नहीं |
| Abstract base class | `class Storage(ABC)` + `@abstractmethod` — एक contract जिसे Python enforce करता है |
| `@property` | `()` के बिना `storage.uri` |
| Callers के लिए एक error type | हर implementation `StorageError` raise करती है |
| Factory | `make_storage(target)` config से class चुनता है |
| Download किए बिना compare | listing से MD5: S3 ETag (hex), GCS `md5_hash` (base64 → hex) |
| बड़ी files, छोटी memory | `md5_of()` एक बार में 1 MB पढ़ता है |
| Environment से config | `os.path.expandvars("${SYNC_S3_BUCKET}")` |
| पहले plan, फिर apply | pure `plan_sync()` → dry run, tests, safety checks |
| बिना cloud के tests | `LocalStorage` + `tempfile` + `assert` |
| Default रूप से safe | `--apply` के बिना dry run; `delete_extra: true` के बिना कभी delete नहीं |
| Partial failure | हर target अपने `try` में; कोई fail हो तो exit code `1` |

---

## 🏋️ Exercises — project को आगे बढ़ाओ

Solutions `solutions/_setup.py` से project के modules import करते हैं। Exercises 3 और 4 `--config other.yaml` accept करती हैं।

### Exercise 1 — क्या backup होगा? 🟢 Easy
`ex1_scan_summary.py` बनाओ: `load_config` और `scan_folder` से **हर file type** की files और bytes print करो, और `exclude` rules से skip होने वाली files list करो:
```
TYPE     FILES   BYTES
.json        1     194
.md          2     286
.txt         1      77
TOTAL        4     557
Excluded: ['docs/draft.tmp']
```
✅ Solution: [`solutions/ex1_scan_summary.py`](solutions/ex1_scan_summary.py)

### Exercise 2 — Markdown sync report 🟢 Easy
`ex2_report_markdown.py` बनाओ: `output/sync-report.json` (`main.py` से लिखी गई) पढ़ो और `output/sync-report.md` लिखो, जिसमें एक table हो — target, status, new, changed, deleted, unchanged, uploaded bytes — और कोई target fail हुआ हो तो "Failures" section:
```
# Sync report - 2026-12-13T17:14:57+00:00

Mode: **applied**

| Target | Status | New | Changed | Deleted | Unchanged | Uploaded |
|---|---|---:|---:|---:|---:|---:|
| local-copy | applied | 0 | 0 | 0 | 4 | 0 B |
```
✅ Solution: [`solutions/ex2_report_markdown.py`](solutions/ex2_report_markdown.py)

### Exercise 3 — Restore और verify 🟡 Medium
जिस backup को कभी restore नहीं किया, वो बस एक उम्मीद है। `ex3_restore.py [target-name]` बनाओ: किसी target का हर object `output/restore/<target>/` में download करो, फिर हर source file का **MD5** restored copy से check करो:
```
Restored 4 file(s) from gs://learner-b43ac6a9ee40/knowledge-base/ to output/restore/gcp/
Verify: all files match the source (MD5)
```
💡 यह सिर्फ़ `storage.list_objects()` और `storage.download()` use करता है — इसलिए **हर** target के लिए चलता है, उनके लिए भी जो अभी exist नहीं करते।

✅ Solution: [`solutions/ex3_restore.py`](solutions/ex3_restore.py)

### Exercise 4 — क्या दो backups identical हैं? 🟡 Medium
`ex4_compare_targets.py A B` बनाओ: दोनों targets list करो और वो keys print करो जो सिर्फ़ A में हैं, सिर्फ़ B में हैं, और दोनों में हैं पर **अलग** हैं (size या MD5):
```
A: s3://learner-5636e01d02aa/knowledge-base/ (5 objects)
B: gs://learner-b43ac6a9ee40/knowledge-base/ (4 objects)
Only in A : ['docs/extra.md']
Only in B : -
Different : -
NOT identical
```
💡 S3 को Cloud Storage से compare करना इसलिए चलता है क्योंकि Step 2 में दोनों MD5 **hex** में बदले गए।

✅ Solution: [`solutions/ex4_compare_targets.py`](solutions/ex4_compare_targets.py)

### Exercise 5 — Backup साफ़ होने से बचाने वाला guard 🔴 Hard
`ex5_delete_guard.py` बनाओ, जिसमें `check_plan(plan, remote_count, local_count, max_delete_ratio=0.5)` हो जो `SafetyError` raise करे जब:
- source **empty** हो पर plan कुछ delete करे (शायद गलत folder), या
- plan remote files का `max_delete_ratio` से ज़्यादा हिस्सा delete करे।

`LocalStorage` और temporary folders से offline test करो:
```
1) first backup          -> OK: +4 ~0 -0
2) one file removed      -> OK: +0 ~0 -1
3) wrong (empty) folder  -> BLOCKED: source is EMPTY but the plan deletes 3 file(s) - wrong folder?
4) most files removed    -> BLOCKED: plan deletes 2 of 3 remote files (more than 50%) - refusing
Backup still has 3 file(s)
```
💡 यह इसीलिए चलता है क्योंकि planning और applying अलग हैं — guard कुछ भी delete होने **से पहले** plan check करता है।

✅ Solution: [`solutions/ex5_delete_guard.py`](solutions/ex5_delete_guard.py)

---

## 🎉 Phase 3 complete!

अब आप AWS और Google Cloud safely setup कर सकते हो, boto3 और Google Cloud libraries use कर सकते हो, real resources बना और clean up कर सकते हो, और एक ऐसा tool design कर सकते हो जो एक interface के पीछे कई clouds में चलता है — ऐसे tests के साथ जिन्हें कोई cloud नहीं चाहिए।

🧹 Clean up: `python lesson-18-boto3-s3-ec2\06_cleanup.py` और `python lesson-19-google-cloud-python\06_cleanup.py`।

➡️ **Next:** Phase 4 — **Cloud पर GenAI**: **Amazon Bedrock** और **Vertex AI** से foundation models call करना।
