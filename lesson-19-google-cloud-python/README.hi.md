# Lesson 19 — Python के साथ Google Cloud: Cloud Storage और Compute Engine

🌐 [English](README.md) | **हिंदी**

🎯 **Interview prep:** इस lesson के [Interview questions & answers](interview-questions.hi.md)

Lessons 17–18 में AWS use किया। अब यही ideas **Google Cloud (GCP)** पर — वो cloud जिसके पीछे **Vertex AI** और Gemini models हैं, जो आप Phase 4 में use करेंगे। आप देखेंगे कि एक cloud SDK आ जाए, तो दूसरा ज़्यादातर जाने-पहचाने ideas के लिए नए names ही है:

| Idea | AWS (boto3) | Google Cloud |
|---|---|---|
| Library | एक: `boto3` | हर service की एक: `google-cloud-storage`, `google-cloud-compute`… |
| Laptop पर sign in | `aws login` | `gcloud auth application-default login` |
| Code credentials कैसे ढूँढता है | credential provider chain | **Application Default Credentials (ADC)** |
| Resources कहाँ रहते हैं | account + **region** | **project** + region/zone |
| File storage | S3 bucket / object | Cloud Storage bucket / **blob** |
| Virtual server | EC2 instance | Compute Engine **VM instance** |
| Owner/cost के लिए labels | tags (`[{"Key":…,"Value":…}]`) | **labels** (plain dict, lowercase) |
| Errors | `ClientError` + code | exception **classes**: `NotFound`, `Conflict`, `Forbidden`… |
| कई pages | paginators | iterators **automatically** page करते हैं |
| लंबे jobs | waiters | **operations**: `.result()` wait करता है |
| Private file share करना | presigned URL | **signed URL** (service account चाहिए) |

| # | Topic | File |
|---|---|---|
| — | Shared helpers (project, zone, bucket name, labels) | [`gcp.py`](gcp.py) |
| 1 | Setup check करना | [`01_check_setup.py`](01_check_setup.py) |
| 2 | अपना lab bucket बनाओ | [`02_buckets.py`](02_buckets.py) |
| 3 | Upload, download और list | [`03_objects.py`](03_objects.py) |
| 4 | Errors, retries और "overwrite मत करो" uploads | [`04_errors_and_retries.py`](04_errors_and_retries.py) |
| 5 | एक Compute Engine VM की life | [`05_compute_lifecycle.py`](05_compute_lifecycle.py) |
| 6 | सब कुछ clean up करो | [`06_cleanup.py`](06_cleanup.py) |
| 7 | Real-world example: project inventory | [`07_real_world_example.py`](07_real_world_example.py) |

---

# Part A — Google Cloud safely setup करना

### Step 1 — Free Trial के साथ account बनाओ

[cloud.google.com/free](https://cloud.google.com/free) पर जाकर Free Trial start करो। Identity verify करने के लिए card चाहिए।

| | क्या मिलता है |
|---|---|
| Free Trial | **90 days के लिए $300 credit**। Trial के दौरान **bill नहीं आता**; end में trial billing account बंद हो जाता है और उसके resources stop हो जाते हैं, जब तक आप upgrade न करो। |
| Free Tier (हमेशा) | छोटे monthly allowances, जिनमें `us-west1`, `us-central1` या `us-east1` में **1 `e2-micro` VM**, **30 GB** standard disk, और **5 GB** Cloud Storage शामिल हैं |

इसीलिए यह lesson **`us-central1` में `e2-micro` VM** और `US-CENTRAL1` में bucket use करता है। Sign up करते समय [Free Tier page](https://cloud.google.com/free) पर current terms पढ़ लो — ये बदलते रहते हैं।

### Step 2 — सिर्फ़ learning के लिए एक project बनाओ

Google Cloud में सब कुछ एक **project** में रहता है। इस course के लिए अलग project बनाओ: console के top पर project picker → **New project** → name `learner-python` → उसकी **project ID** note करो (जैसे `learner-python-482113`)।

💡 अलग project सबसे अच्छा safety net है: काम खत्म होने पर **project delete करने से उसके अंदर का सब कुछ delete हो जाता है**।

### Step 3 — Budget alert set करो

**Billing** → **Budgets & alerts** → **Create budget** → scope: आपका learning project → amount **$1** → 50%, 90%, 100% पर alerts → email।

⚠️ Google Cloud budget आपको **alert** करता है; spending **रोकता नहीं**। Clean up करना फिर भी आपका काम है।

### Step 4 — gcloud CLI install करो

PowerShell में:

```powershell
(New-Object Net.WebClient).DownloadFile("https://dl.google.com/dl/cloudsdk/channels/rapid/GoogleCloudSDKInstaller.exe", "$env:Temp\GoogleCloudSDKInstaller.exe")
& $env:Temp\GoogleCloudSDKInstaller.exe
```

फिर एक **नई** PowerShell window खोलकर run करो:

```powershell
gcloud init
```

यह आपको sign in कराता है (browser), और default project पूछता है — अपना learning project चुनो।

### Step 5 — Python को अपने credentials दो (ADC)

`gcloud init` **CLI** को sign in कराता है। Python libraries एक अलग login use करती हैं, जिसे **Application Default Credentials** कहते हैं:

```powershell
gcloud auth application-default login
```

Browser खुलता है; sign in करो। यह आपके computer पर एक credentials file save करता है, जिसे हर Google Cloud library automatically ढूँढ लेती है। कभी भी `gcloud auth application-default revoke` से हटा सकते हो।

> 🔑 **Service account key file क्यों नहीं?** Download की गई JSON key एक robot account का permanent password है — AWS access keys का GCP version — और Google इन्हें recommend नहीं करता। Laptop पर ADC use करो; Google Cloud के अंदर code VM / Cloud Run / Cloud Function का **attached service account** automatically use करता है।

### Step 6 — APIs on करो

हर Google Cloud service की एक API है, जिसे पहले आपके project में **enable** करना पड़ता है:

```powershell
gcloud services enable storage.googleapis.com compute.googleapis.com
```

### Step 7 — Libraries install करो

```powershell
python -m pip install -r lesson-19-google-cloud-python\requirements.txt
python lesson-19-google-cloud-python\01_check_setup.py
```

💡 **Permissions:** अपने project में आप **Owner** हो, इसलिए सब कुछ चलता है। Company project में आपको narrower roles मिलते, जैसे एक bucket के लिए `roles/storage.objectAdmin` — Lesson 18 की `learner` policy वाला same least-privilege idea।

---

## 🧪 Practice mode — आपके computer पर Cloud Storage (optional)

[gcp-storage-emulator](https://github.com/oittaa/gcp-storage-emulator) एक छोटा fake Cloud Storage server है। `STORAGE_EMULATOR_HOST` set हो, तो storage library इसे automatically use करती है।

**Terminal 1** — इसे start करो (खुला रखो):

```powershell
gcp-storage-emulator start --port=9023 --in-memory
```

**Terminal 2**:

```powershell
$env:STORAGE_EMULATOR_HOST = "http://localhost:9023"
$env:GOOGLE_CLOUD_PROJECT = "learner-demo"
python lesson-19-google-cloud-python\02_buckets.py
```

Parts 1–4, 6 और 7 practice mode में चलते हैं। **Part 5 (Compute Engine) के लिए real project चाहिए** — Compute Engine का कोई local emulator नहीं है, इसलिए script बताकर रुक जाती है। Emulator असली service से simple है: यह labels या locations नहीं रखता, और upload preconditions ignore करता है (Part 4)। जहाँ नीचे के outputs अलग हैं, वहाँ यह README वो दिखाता है जो **real** Google Cloud print करता है।

---

# Part B — Google Cloud libraries

## 1. Setup check करना

▶️ Code: [`01_check_setup.py`](01_check_setup.py) · Run: `python lesson-19-google-cloud-python\01_check_setup.py`

```python
import google.auth

credentials, project = google.auth.default()      # हर Google Cloud library credentials ऐसे ही ढूँढती है
```

**Application Default Credentials (ADC)** इस order में देखता है और जो पहले मिले वही use करता है:

| Order | कहाँ | Typical use |
|---|---|---|
| 1 | `GOOGLE_APPLICATION_CREDENTIALS` environment variable → एक credentials file | CI, special setups (key files से बचो) |
| 2 | `gcloud auth application-default login` से बनी file | ✅ आपका laptop |
| 3 | machine का **attached service account** (VM, Cloud Run, Cloud Functions, GKE) | ✅ Google Cloud में चलने वाला code |

boto3 जैसा ही idea: आपका code credentials का ज़िक्र ही नहीं करता, इसलिए laptop पर और cloud में बिना बदले चलता है।

Example output (आपकी project ID अलग होगी):

```
google-cloud-storage  : 3.18.1
google-cloud-compute  : 1.59.0
google-auth           : 2.63.5
Credentials           : found (Credentials)
Project               : learner-python-482113
Zone for this lesson  : us-central1-a  (region us-central1)
```

---

## 2. अपना lab bucket बनाओ

▶️ Code: [`02_buckets.py`](02_buckets.py) · Run: `python lesson-19-google-cloud-python\02_buckets.py`

```python
from google.cloud import storage

client = storage.Client(project=gcp.project_id())

bucket = client.bucket(name)                      # एक LOCAL object - अभी कुछ भेजा नहीं गया
bucket.labels = {"created-by": "learner"}
bucket.iam_configuration.uniform_bucket_level_access_enabled = True
bucket.iam_configuration.public_access_prevention = "enforced"
client.create_bucket(bucket, location="US-CENTRAL1")   # अब यह exist करता है
```

Style पर ध्यान दो: आप एक **local object** बनाते हो, उसकी properties attributes की तरह set करते हो (Lesson 15), फिर **एक call** उसे भेजती है। `client.bucket(name)` कभी Google से contact नहीं करता; `client.get_bucket(name)` करता है (और bucket न हो तो `NotFound` से fail होता है)।

| Setting | मतलब |
|---|---|
| `uniform_bucket_level_access_enabled` | access **सिर्फ़** IAM से control होता है, per-object ACLs से नहीं — simple और safe |
| `public_access_prevention = "enforced"` | कोई भी इस bucket या उसकी files को कभी public नहीं कर सकता |
| `location` | एक region (`US-CENTRAL1`), या extra availability के लिए multi-region (`US`, `EU`) |

Real Google Cloud पर (आपके bucket का name अलग होगा):

```
Created bucket: learner-04d5c49f4252
Location      : US-CENTRAL1
Storage class : STANDARD
Labels        : {'created-by': 'learner'}
Public access : enforced
Your learner buckets: ['learner-04d5c49f4252']
```

(Practice mode में `US`, `{}` और `inherited` दिखता है — emulator वो settings नहीं रखता।)

Bucket names S3 की तरह **global** हैं, इसलिए `gcp.new_bucket_name()` एक random part जोड़ता है। **Labels** plain dict हैं, पर keys और values **lowercase** होनी चाहिए (letters, digits, `_`, `-`)।

---

## 3. Upload, download और list

▶️ Code: [`03_objects.py`](03_objects.py) · Run: `python lesson-19-google-cloud-python\03_objects.py`

Cloud Storage में object को **blob** कहते हैं:

| Task | Code |
|---|---|
| file upload | `bucket.blob("notes/runbook.md").upload_from_filename(path)` |
| data upload | `bucket.blob(name).upload_from_string(text, content_type="application/json")` |
| info (या `None`) | `bucket.get_blob(name)` → `.size`, `.content_type`, `.metadata`, `.updated` |
| read | `blob.download_as_text()` / `blob.download_as_bytes()` |
| file download | `blob.download_to_filename(path)` |
| exists? | `blob.exists()` |

`upload_from_filename` file extension से **content type guess करता है** — यह boto3 आपके लिए नहीं करता।

**Listing:** iterator अगला page **खुद** fetch करता है — paginator की ज़रूरत नहीं:

```python
for item in client.list_blobs(bucket, prefix="reports/"):
    print(item.name, item.size)
```

"Folders" S3 जैसे ही काम करते हैं — `/` वाले names, `delimiter="/"` से grouped:

```python
blobs = client.list_blobs(bucket, delimiter="/")
top_level_files = [b.name for b in blobs]       # पहले loop करो...
print(blobs.prefixes)                           # ...फिर .prefixes भरता है: {'notes/', 'reports/'}
```

```
Uploaded sample_files/
Size 63 bytes, type application/json, metadata {'created-by': 'lesson-19'}
Downloaded into Python: {'service': 'payments', 'errors': 3, 'status': 'investigating'}
Downloaded to output/downloads/runbook.md
  reports/2026-12-01-costs.json         100 B  application/json
  reports/2026-12-02-costs.json          98 B  application/json
  reports/latest.json                    63 B  application/json
reports/ total: 261 B
Top level: folders ['notes/', 'reports/'], files []
```

---

## 4. Errors, retries और "overwrite मत करो" uploads

▶️ Code: [`04_errors_and_retries.py`](04_errors_and_retries.py) · Run: `python lesson-19-google-cloud-python\04_errors_and_retries.py`

Code वाले एक `ClientError` की जगह, Google Cloud हर तरह के error के लिए `google.api_core.exceptions` से **अलग exception class** raise करता है:

```python
from google.api_core import exceptions

try:
    bucket.blob("does/not/exist.txt").download_as_text()
except exceptions.NotFound:
    ...
```

| Class | HTTP | Typical कारण |
|---|---|---|
| `BadRequest` | 400 | invalid value (जैसे uppercase label) |
| `Unauthorized` | 401 | sign in नहीं / credentials expired |
| `Forbidden` | 403 | permission नहीं, **या API enabled नहीं** |
| `NotFound` | 404 | गलत name, या गलत project |
| `Conflict` | 409 | name पहले से लिया हुआ; bucket empty नहीं |
| `PreconditionFailed` | 412 | `if_generation_match` जैसी condition fail हुई |
| `TooManyRequests` | 429 | rate limit (automatically retry होता है) |

ये एक family बनाते हैं (Lesson 15, inheritance): `NotFound` → `ClientError` → `GoogleAPICallError`। जिसे handle कर सकते हो वही specific class catch करो; बाकी को खुलकर crash होने दो।

**Retries और timeouts** हर call के arguments हैं। Storage library safe operations पहले से retry करती है; आप total time budget और per-request timeout set कर सकते हो:

```python
from google.cloud.storage.retry import DEFAULT_RETRY

blob = bucket.get_blob(name, retry=DEFAULT_RETRY.with_timeout(30), timeout=10)
```

**गलती से overwrite मत करो।** हर object का एक **generation** number होता है। `if_generation_match=0` मतलब "सिर्फ़ तब जब अभी कोई object नहीं है" — उन reports के लिए safe जिन्हें कभी replace नहीं होना चाहिए:

```python
bucket.blob("reports/final.json").upload_from_string(data, if_generation_match=0)
# दूसरी बार: google.api_core.exceptions.PreconditionFailed (412)
```

Real Google Cloud पर:

```
NotFound   : HTTP 404
NotFound   : that bucket does not exist
exists()   : True / False
NotFound is a ClientError?    True
ClientError is a GoogleAPICallError? True
With retry : got reports/latest.json
Second upload: rejected (412 PreconditionFailed) - the first version is safe
```

(Emulator preconditions ignore करता है, इसलिए practice mode में "accepted - the practice emulator ignores preconditions" print होता है।)

---

## 5. एक Compute Engine VM की life

▶️ Code: [`05_compute_lifecycle.py`](05_compute_lifecycle.py) · Run: `python lesson-19-google-cloud-python\05_compute_lifecycle.py`

**सिर्फ़ real project।** Cost: `us-central1` में एक `e2-micro` कुछ minutes के लिए — Free Tier के अंदर।

**Step 1 — newest image।** AMIs की तरह image names हर update के साथ बदलते हैं, इसलिए किसी **image family** की newest image माँगो:

```python
image = compute_v1.ImagesClient().get_from_family(project="debian-cloud", family="debian-12")
```

**Step 2 — VM को objects के रूप में describe करो।** Compute library dicts की जगह typed request objects use करती है — field name में typo हो, तो कुछ भेजे जाने से पहले **तुरंत** fail होता है:

```python
instance = compute_v1.Instance(
    name=name,
    machine_type=f"zones/{zone}/machineTypes/e2-micro",
    labels={"created-by": "learner"},
    disks=[compute_v1.AttachedDisk(
        boot=True, auto_delete=True,                       # VM के साथ disk भी delete
        initialize_params=compute_v1.AttachedDiskInitializeParams(
            source_image=image.self_link, disk_size_gb=10,
            disk_type=f"zones/{zone}/diskTypes/pd-standard"),
    )],
    network_interfaces=[compute_v1.NetworkInterface(network="global/networks/default")],
)
```

Network interface में कोई `access_configs` नहीं, मतलब **कोई public IP नहीं** — internet से कोई इस तक नहीं पहुँच सकता।

**Step 3 — operations।** `insert`, `stop`, `start` और `delete` एक **operation** (long-running job) return करते हैं। `.result()` काम पूरा होने तक wait करता है और fail होने पर error raise करता है — waiter का Google version:

```python
instances.insert(project=project, zone=zone, instance_resource=instance).result(timeout=300)
```

**Step 4 — हमेशा delete करो**, `finally` में (Lesson 12):

```python
try:
    ...  # status लो, stop, start
finally:
    instances.delete(project=project, zone=zone, instance=name).result(timeout=300)
```

Example output (image name, VM name और times अलग होंगे — create और delete में लगभग एक-एक minute लगता है):

```
Latest Debian 12 image: debian-12-bookworm-v20261210
Created lesson-19-demo-1797176916 in us-central1-a after 18s
Status RUNNING, internal IP 10.128.0.2
Status TERMINATED (no CPU/RAM charge now, the disk still costs a little)
Status RUNNING again
Deleted lesson-19-demo-1797176916 after 95s - nothing left running
```

⚠️ **Confusing name alert:** **stopped** Compute Engine VM का status **`TERMINATED`** होता है — वो अब भी exist करता है और फिर start हो सकता है। Delete करना `delete` है। (AWS में "terminated" मतलब deleted!)

| Status | CPU/RAM charge? | Disk charge? | Data रहता है? |
|---|---|---|---|
| `RUNNING` | ✅ | ✅ | ✅ |
| `TERMINATED` (stopped) | ❌ | ✅ | ✅ |
| deleted | ❌ | ❌ (`auto_delete=True` के साथ) | ❌ गया |

---

## 6. सब कुछ clean up करो

▶️ Code: [`06_cleanup.py`](06_cleanup.py) · Run: `python lesson-19-google-cloud-python\06_cleanup.py`

Lab bucket (`output/state.json` से) और **हर zone में `created-by=learner` label वाला हर VM** ढूँढती है, दिखाती है, पूछती है, फिर delete करती है:

```python
request = compute_v1.AggregatedListInstancesRequest(project=project)
for zone_path, scoped in instances.aggregated_list(request=request):   # एक call में सारे zones
    for vm in scoped.instances:
        if vm.labels.get("created-by") == "learner":
            ...
```

Bucket delete होने से पहले **empty** होना चाहिए, इसलिए script पहले blobs delete करती है।

Example:

```
Project  : learner-python-482113
Bucket   : learner-04d5c49f4252
VMs      : (none)
Delete all of this? Type 'yes': yes
Deleted 8 object(s) and bucket learner-04d5c49f4252
```

🧹 और course खत्म होने पर: **IAM & Admin → Settings → Shut down** से learning project बंद करो — उसके अंदर का सब कुछ हटाने का guaranteed तरीका।

---

## 7. Real-world example: project inventory

▶️ Code: [`07_real_world_example.py`](07_real_world_example.py) · Run: `python lesson-19-google-cloud-python\07_real_world_example.py`

Lesson 17 की inventory, Google Cloud style: हर bucket उसकी location, storage class और public-access setting के साथ (और हमारे buckets के लिए size), और **हर zone का हर VM** — एक ही `aggregated_list` call से, जहाँ AWS में regions पर loop चाहिए था। Report आपके bucket में dated name से save होती है।

Example:

```
Project learner-python-482113: 1 bucket(s)
  learner-04d5c49f4252           US-CENTRAL1  STANDARD  public=enforced, 6 objects, 542 B
VMs: 0 total, 0 running
Saved report: gs://learner-04d5c49f4252/inventory/2026/12/13/inventory-154813.json
```

`gs://bucket/name` Cloud Storage location लिखने का standard तरीका है (S3 के लिए `s3://` जैसा)।

### 🌍 Real projects में यह कहाँ use होता है?

| Pattern | Real use |
|---|---|
| Cloud Storage buckets | data lakes, ML datasets और models, backups, static website files |
| `public_access_prevention="enforced"` | ज़्यादातर companies का standard security rule |
| `if_generation_match=0` | ऐसे jobs जो कभी results overwrite नहीं करने चाहिए; safe concurrent writers |
| `aggregated_list` | inventories, सारे zones में cost और security audits |
| labels | हर team/project की cost reports (billing export label से group करता है) |
| operations `.result()` | automation scripts का हर create/delete step |
| GenAI | **Vertex AI** training data और RAG documents `gs://` paths से पढ़ता है, और batch predictions results Cloud Storage में लिखते हैं (Phase 4) |

---

## ⚠️ Common mistakes

### 1. Application Default Credentials नहीं
```
google.auth.exceptions.DefaultCredentialsError: Your default credentials were not found. To set up Application Default Credentials, see https://cloud.google.com/docs/authentication/external/set-up-adc for more information.
```
✅ `gcloud auth application-default login`। ध्यान दो: Python libraries के लिए `gcloud auth login` (CLI) काफ़ी **नहीं** है।

### 2. Project नहीं
```
OSError: Project was not passed and could not be determined from the environment.
```
✅ `gcloud config set project YOUR_PROJECT_ID`, या `storage.Client(project="...")`, या `GOOGLE_CLOUD_PROJECT` set करो।

### 3. API enabled नहीं
```
google.api_core.exceptions.Forbidden: 403 ... Compute Engine API has not been used in project ... before or it is disabled. Enable it by visiting https://console.developers.google.com/apis/api/compute.googleapis.com/overview?project=...
```
✅ `gcloud services enable compute.googleapis.com` — फिर एक minute wait करो।

### 4. Bucket name पहले से लिया हुआ
```
google.api_core.exceptions.Conflict: 409 POST https://storage.googleapis.com/storage/v1/b?project=...: Your previous request to create the named bucket succeeded and you already own it.
```
या `The requested bucket name is not available` — किसी और के पास है। ✅ Name में random part use करो।

### 5. ऐसा bucket delete करना जो empty नहीं है
```
google.api_core.exceptions.Conflict: 409 DELETE https://storage.googleapis.com/storage/v1/b/learner-...: The bucket you tried to delete is not empty.
```
✅ पहले blobs delete करो (`06_cleanup.py` देखो)।

### 6. Loop से पहले `.prefixes` पढ़ना 🔴 (error नहीं, empty result!)
```python
❌ blobs = client.list_blobs(bucket, delimiter="/")
print(blobs.prefixes)            # set()  <- अभी कुछ fetch नहीं हुआ
```
✅ पहले iterator पर loop करो (या `list(blobs)`), फिर `blobs.prefixes` पढ़ो → `{'a/'}`।

### 7. अपने user login से signed URLs
```python
❌ blob.generate_signed_url(version="v4", expiration=300)
```
```
AttributeError: you need a private key to sign credentials.the credentials you are currently using <class '...'> just contains a token. ...
```
✅ Signing के लिए **service account** चाहिए। Production में service account के रूप में चलने वाला code sign कर सकता है (IAM "sign blob" permission के साथ); इसके लिए key files download करने से बचो।

### 8. `TERMINATED` को deleted समझना 🔴 (error नहीं, disk के पैसे लगते रहते हैं!)
✅ Compute Engine में `TERMINATED` = **stopped**। VM हटाने के लिए `delete` call करो।

### 9. Disks पीछे छूट जाना 🔴 (error नहीं, हर महीने bill!)
✅ Boot disks पर `auto_delete=True` use करो, और clean up के बाद **Compute Engine → Disks** check करो।

### 10. Laptop पर service account key files 🔴 (error नहीं, permanent password!)
✅ Laptop पर अपने user account के साथ ADC; cloud में attached service accounts।

---

## Quick recap

| Task | Code |
|---|---|
| Python के लिए sign in | `gcloud auth application-default login` |
| Credentials + project | `google.auth.default()` |
| API enable करना | `gcloud services enable compute.googleapis.com` |
| Storage client | `storage.Client(project=...)` |
| Bucket बनाना | `client.create_bucket(client.bucket(name), location="US-CENTRAL1")` |
| Upload | `bucket.blob(name).upload_from_filename(path)` / `.upload_from_string(data, content_type=...)` |
| Download | `blob.download_as_text()` / `.download_to_filename(path)` |
| Info / exists | `bucket.get_blob(name)` (या `None`) / `blob.exists()` |
| List | `client.list_blobs(bucket, prefix=..., delimiter="/")` — automatically page करता है |
| Overwrite मत करो | `upload_from_string(..., if_generation_match=0)` |
| Errors | `from google.api_core import exceptions` → `except exceptions.NotFound:` |
| Retry + timeout | `retry=DEFAULT_RETRY.with_timeout(30), timeout=10` |
| Newest image | `ImagesClient().get_from_family(project="debian-cloud", family="debian-12")` |
| VM बनाना | `InstancesClient().insert(project=, zone=, instance_resource=compute_v1.Instance(...)).result()` |
| Stop / start / delete | `.stop(...)` / `.start(...)` / `.delete(...)` + `.result()` |
| सारे zones | `aggregated_list(request=compute_v1.AggregatedListInstancesRequest(project=...))` |

---

## 🏋️ Exercises

पहले `02_buckets.py` run करो। हर file `lesson-19-google-cloud-python` folder में बनाओ (solutions lesson folder को `sys.path` में add करते हैं ताकि `import gcp` कर सकें)। पहले खुद try करो, फिर solution देखो। आख़िर में `06_cleanup.py` चलाओ।

### Exercise 1 — Folder upload करो, जो है उसे skip करो 🟢 Easy
`ex1_upload_folder.py` बनाओ, जिसमें `upload_folder(bucket, folder, prefix)` हो जो `sample_files/` को `backup/` पर upload करे, sub-folders बनाए रखे, और bucket में same size के साथ पहले से मौजूद files **skip** करे। Bucket को **एक बार** list करो (हर file के लिए एक call नहीं)। दो बार run करो:
```
Run 1: uploaded 4, skipped 0
Run 2: uploaded 0, skipped 4
  backup/notes/prompts.txt                 text/plain
  backup/notes/runbook.md                  text/markdown
  backup/reports/2026-12-01-costs.json     application/json
  backup/reports/2026-12-02-costs.json     application/json
```
✅ Solution: [`solutions/ex1_upload_folder.py`](solutions/ex1_upload_folder.py)

### Exercise 2 — Folder sizes 🟢 Easy
`ex2_folder_sizes.py` बनाओ: हर top-level "folder" का object count और size, सबसे बड़ा पहले। Parts 2–4, Part 7 और Exercise 1 के बाद:
```
backup/          4 objects     465 B
inventory/       1 objects     330 B
reports/         4 objects     275 B
notes/           2 objects     267 B
TOTAL           11 objects    1.3 KB
```
(Lesson 18 की Exercise 2 से compare करो — same logic, अलग library।)

✅ Solution: [`solutions/ex2_folder_sizes.py`](solutions/ex2_folder_sizes.py)

### Exercise 3 — Reports archive करो (एक "move") 🟡 Medium
ज़्यादातर buckets में "move" या "rename" असल में **copy + delete** है (`bucket.rename_blob()` भी पीछे यही करता है)। `ex3_archive_reports.py` बनाओ, जिसमें `archive(bucket, source_prefix, archive_prefix)` हो जो `reports/` के अंदर का सब कुछ `bucket.copy_blob(...)` और फिर `blob.delete()` से `archive/YYYY-MM-DD/reports/` में move करे:
```
Moved 4 object(s):
  archive/2026-12-13/reports/2026-12-01-costs.json
  archive/2026-12-13/reports/2026-12-02-costs.json
  archive/2026-12-13/reports/final.json
  archive/2026-12-13/reports/latest.json
Left under reports/: []
```
💡 Bucket change करने **से पहले** iterator को `list(...)` में बदल लो। `copy_blob` Google Cloud के अंदर copy करता है — कुछ download नहीं होता।

✅ Solution: [`solutions/ex3_archive_reports.py`](solutions/ex3_archive_reports.py)

### Exercise 4 — VM बनाने से पहले उसका spec check करो 🟡 Medium
**Offline** चलती है — कुछ create नहीं होता। `ex4_vm_spec.py` बनाओ, जिसमें हों:
- `problems_in(name, machine_type, labels)` — problems की list return करता है: VM name rules (lowercase letters, digits, `-`, letter से शुरू, max 63), machine type `e2-micro` या `e2-small` होना चाहिए, label keys/values lowercase होने चाहिए (`re` use करो), और ज़रूरी `owner` label।
- `build_vm(...)` — सारी problems के साथ `ValueError` raise करता है, या `compute_v1.Instance` return करता है।
```
OK: report-worker-1, zones/us-central1-a/machineTypes/e2-micro, labels {'owner': 'alex', 'env': 'dev'}, disk 10 GB
Rejected Report_Worker: bad VM name 'Report_Worker' (lowercase letters, digits and -, start with a letter)
Rejected gpu-box: machine type a2-highgpu-1g not allowed (use ['e2-micro', 'e2-small']); bad label key 'Owner'; bad label value 'Alex' for Owner; missing required label 'owner'
```
💡 Requests को भेजने **से पहले** check करना — teams automation में महँगी गलतियाँ (जैसे GPU VM) ऐसे ही रोकती हैं।

✅ Solution: [`solutions/ex4_vm_spec.py`](solutions/ex4_vm_spec.py)

### Exercise 5 — Multi-cloud backup: Cloud Storage → S3 🔴 Hard
`ex5_backup_to_s3.py` बनाओ, जो आपके GCS lab bucket के हर blob को **Lesson 18 के S3 lab bucket** में `gcs-backup/` के नीचे copy करे, content type बनाए रखे, और S3 में same size के साथ पहले से मौजूद objects **skip** करे। S3 bucket name `lesson-18-boto3-s3-ec2/output/state.json` से पढ़ो। दो बार run करो:
```
gs://learner-69a9d094af21  ->  s3://learner-91c1d26655f3/gcs-backup/
Run 1: copied 11 (1.3 KB), skipped 0
Run 2: copied 0 (0 B), skipped 11
In S3 now: 11 object(s), e.g. ['gcs-backup/backup/notes/prompts.txt', 'gcs-backup/backup/notes/runbook.md']
```
दोनों real clouds के साथ चलता है, या practice mode में **दोनों** emulators चलाकर (S3 के लिए moto + Cloud Storage emulator)। बाद में **दोनों** cleanup scripts चलाओ।

💡 Real multi-cloud backup tools का core यही है — एक cloud से `download_as_bytes()`, दूसरे पर `put_object()`। (बड़ी files के लिए सब कुछ memory में load करने की जगह stream करते।)

✅ Solution: [`solutions/ex5_backup_to_s3.py`](solutions/ex5_backup_to_s3.py)

---

🧹 **खत्म?** `python lesson-19-google-cloud-python\06_cleanup.py` — फिर console में **Cloud Storage** और **Compute Engine → VM instances / Disks** एक बार देख लो।

➡️ **Next:** [Lesson 20](../lesson-20-project-multicloud-sync/) — **Project #3**, Phase 3 का आख़िरी project: एक tool जो AWS और Google Cloud **दोनों** के साथ काम करता है।
