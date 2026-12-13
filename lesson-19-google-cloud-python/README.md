# Lesson 19 — Google Cloud with Python: Cloud Storage and Compute Engine

🌐 **English** | [हिंदी](README.hi.md)

🎯 **Interview prep:** [Interview questions & answers](interview-questions.md) for this lesson

Lessons 17–18 used AWS. Now the same ideas on **Google Cloud (GCP)** — the cloud behind **Vertex AI** and the Gemini models you'll use in Phase 4. You'll see that once you know one cloud SDK, the second one is mostly new names for familiar ideas:

| Idea | AWS (boto3) | Google Cloud |
|---|---|---|
| Library | one: `boto3` | one per service: `google-cloud-storage`, `google-cloud-compute`… |
| Sign in on your laptop | `aws login` | `gcloud auth application-default login` |
| How code finds credentials | credential provider chain | **Application Default Credentials (ADC)** |
| Where resources live | account + **region** | **project** + region/zone |
| File storage | S3 bucket / object | Cloud Storage bucket / **blob** |
| Virtual server | EC2 instance | Compute Engine **VM instance** |
| Labels for owner/cost | tags (`[{"Key":…,"Value":…}]`) | **labels** (a plain dict, lowercase) |
| Errors | `ClientError` + code | exception **classes**: `NotFound`, `Conflict`, `Forbidden`… |
| Many pages | paginators | iterators page **automatically** |
| Long jobs | waiters | **operations**: `.result()` waits |
| Share a private file | presigned URL | **signed URL** (needs a service account) |

| # | Topic | File |
|---|---|---|
| — | Shared helpers (project, zone, bucket name, labels) | [`gcp.py`](gcp.py) |
| 1 | Check your setup | [`01_check_setup.py`](01_check_setup.py) |
| 2 | Create your lab bucket | [`02_buckets.py`](02_buckets.py) |
| 3 | Upload, download and list | [`03_objects.py`](03_objects.py) |
| 4 | Errors, retries and "don't overwrite" uploads | [`04_errors_and_retries.py`](04_errors_and_retries.py) |
| 5 | A Compute Engine VM's life | [`05_compute_lifecycle.py`](05_compute_lifecycle.py) |
| 6 | Clean up everything | [`06_cleanup.py`](06_cleanup.py) |
| 7 | Real-world example: project inventory | [`07_real_world_example.py`](07_real_world_example.py) |

---

# Part A — Set up Google Cloud safely

### Step 1 — Create an account with the Free Trial

Go to [cloud.google.com/free](https://cloud.google.com/free) and start the Free Trial. You'll need a card to verify your identity.

| | What you get |
|---|---|
| Free Trial | **$300 credit for 90 days**. You're **not billed** during the trial; at the end, the trial billing account is closed and its resources are stopped unless you upgrade. |
| Free Tier (always) | small monthly allowances, including **1 `e2-micro` VM** in `us-west1`, `us-central1` or `us-east1`, **30 GB** standard disk, and **5 GB** of Cloud Storage |

That's why this lesson uses an **`e2-micro` VM in `us-central1`** and a bucket in `US-CENTRAL1`. Read the current terms on the [Free Tier page](https://cloud.google.com/free) when you sign up — they change.

### Step 2 — Create a project just for learning

Everything in Google Cloud lives in a **project**. Make a separate one for this course: the project picker at the top of the console → **New project** → name `learner-python` → note its **project ID** (e.g. `learner-python-482113`).

💡 A separate project is the best safety net: when you're done, **deleting the project deletes everything in it**.

### Step 3 — Set a budget alert

**Billing** → **Budgets & alerts** → **Create budget** → scope: your learning project → amount **$1** → alerts at 50%, 90%, 100% → email.

⚠️ A Google Cloud budget **alerts** you; it does **not** stop spending. Cleaning up is still your job.

### Step 4 — Install the gcloud CLI

In PowerShell:

```powershell
(New-Object Net.WebClient).DownloadFile("https://dl.google.com/dl/cloudsdk/channels/rapid/GoogleCloudSDKInstaller.exe", "$env:Temp\GoogleCloudSDKInstaller.exe")
& $env:Temp\GoogleCloudSDKInstaller.exe
```

Then open a **new** PowerShell window and run:

```powershell
gcloud init
```

It signs you in (browser), and asks for a default project — choose your learning project.

### Step 5 — Give Python your credentials (ADC)

`gcloud init` signs in the **CLI**. Python libraries use a separate login called **Application Default Credentials**:

```powershell
gcloud auth application-default login
```

A browser opens; sign in. This saves a credentials file on your computer that every Google Cloud library finds automatically. Remove it any time with `gcloud auth application-default revoke`.

> 🔑 **Why not a service account key file?** A downloaded JSON key is a permanent password for a robot account — the GCP version of AWS access keys — and Google recommends against them. On your laptop use ADC; inside Google Cloud, code uses the **attached service account** of the VM / Cloud Run / Cloud Function automatically.

### Step 6 — Turn on the APIs

Each Google Cloud service has an API that must be **enabled** in your project first:

```powershell
gcloud services enable storage.googleapis.com compute.googleapis.com
```

### Step 7 — Install the libraries

```powershell
python -m pip install -r lesson-19-google-cloud-python\requirements.txt
python lesson-19-google-cloud-python\01_check_setup.py
```

💡 **Permissions:** in your own project you are the **Owner**, so everything works. In a company project you'd get narrower roles, such as `roles/storage.objectAdmin` for one bucket — the same least-privilege idea as the `learner` policy in Lesson 18.

---

## 🧪 Practice mode — Cloud Storage on your computer (optional)

[gcp-storage-emulator](https://github.com/oittaa/gcp-storage-emulator) is a small fake Cloud Storage server. The storage library uses it automatically when `STORAGE_EMULATOR_HOST` is set.

**Terminal 1** — start it (keep it open):

```powershell
gcp-storage-emulator start --port=9023 --in-memory
```

**Terminal 2**:

```powershell
$env:STORAGE_EMULATOR_HOST = "http://localhost:9023"
$env:GOOGLE_CLOUD_PROJECT = "learner-demo"
python lesson-19-google-cloud-python\02_buckets.py
```

Parts 1–4, 6 and 7 work in practice mode. **Part 5 (Compute Engine) needs a real project** — there's no local Compute Engine emulator, so the script tells you and stops. The emulator is simpler than the real service: it doesn't keep labels or locations, and it ignores upload preconditions (Part 4). Where the outputs below differ, this README shows what **real** Google Cloud prints.

---

# Part B — The Google Cloud libraries

## 1. Check your setup

▶️ Code: [`01_check_setup.py`](01_check_setup.py) · Run: `python lesson-19-google-cloud-python\01_check_setup.py`

```python
import google.auth

credentials, project = google.auth.default()      # how EVERY Google Cloud library finds credentials
```

**Application Default Credentials (ADC)** looks in this order and uses the first it finds:

| Order | Where | Typical use |
|---|---|---|
| 1 | `GOOGLE_APPLICATION_CREDENTIALS` environment variable → a credentials file | CI, special setups (avoid key files) |
| 2 | the file made by `gcloud auth application-default login` | ✅ your laptop |
| 3 | the **attached service account** of the machine (VM, Cloud Run, Cloud Functions, GKE) | ✅ code running in Google Cloud |

Same idea as boto3: your code never mentions credentials, so it runs unchanged on your laptop and in the cloud.

Example output (your project ID will differ):

```
google-cloud-storage  : 3.18.1
google-cloud-compute  : 1.59.0
google-auth           : 2.63.5
Credentials           : found (Credentials)
Project               : learner-python-482113
Zone for this lesson  : us-central1-a  (region us-central1)
```

---

## 2. Create your lab bucket

▶️ Code: [`02_buckets.py`](02_buckets.py) · Run: `python lesson-19-google-cloud-python\02_buckets.py`

```python
from google.cloud import storage

client = storage.Client(project=gcp.project_id())

bucket = client.bucket(name)                      # a LOCAL object - nothing is sent yet
bucket.labels = {"created-by": "learner"}
bucket.iam_configuration.uniform_bucket_level_access_enabled = True
bucket.iam_configuration.public_access_prevention = "enforced"
client.create_bucket(bucket, location="US-CENTRAL1")   # now it exists
```

Notice the style: you build a **local object**, set its properties as attributes (Lesson 15), then **one call** sends it. `client.bucket(name)` never contacts Google; `client.get_bucket(name)` does (and fails with `NotFound` if it doesn't exist).

| Setting | Meaning |
|---|---|
| `uniform_bucket_level_access_enabled` | access is controlled **only** by IAM, not per-object ACLs — simpler and safer |
| `public_access_prevention = "enforced"` | nobody can ever make this bucket or its files public |
| `location` | a region (`US-CENTRAL1`), or a multi-region (`US`, `EU`) for extra availability |

On real Google Cloud (your bucket name will differ):

```
Created bucket: learner-04d5c49f4252
Location      : US-CENTRAL1
Storage class : STANDARD
Labels        : {'created-by': 'learner'}
Public access : enforced
Your learner buckets: ['learner-04d5c49f4252']
```

(Practice mode shows `US`, `{}` and `inherited` — the emulator doesn't keep those settings.)

Bucket names are **global**, just like S3, so `gcp.new_bucket_name()` adds a random part. **Labels** are a plain dict, but keys and values must be **lowercase** (letters, digits, `_`, `-`).

---

## 3. Upload, download and list

▶️ Code: [`03_objects.py`](03_objects.py) · Run: `python lesson-19-google-cloud-python\03_objects.py`

In Cloud Storage an object is called a **blob**:

| Task | Code |
|---|---|
| upload a file | `bucket.blob("notes/runbook.md").upload_from_filename(path)` |
| upload data | `bucket.blob(name).upload_from_string(text, content_type="application/json")` |
| info (or `None`) | `bucket.get_blob(name)` → `.size`, `.content_type`, `.metadata`, `.updated` |
| read | `blob.download_as_text()` / `blob.download_as_bytes()` |
| download a file | `blob.download_to_filename(path)` |
| exists? | `blob.exists()` |

`upload_from_filename` **guesses the content type** from the file extension — one thing boto3 doesn't do for you.

**Listing:** the iterator fetches the next page **by itself** — no paginator needed:

```python
for item in client.list_blobs(bucket, prefix="reports/"):
    print(item.name, item.size)
```

"Folders" work like S3 — names with `/`, grouped by `delimiter="/"`:

```python
blobs = client.list_blobs(bucket, delimiter="/")
top_level_files = [b.name for b in blobs]       # loop FIRST...
print(blobs.prefixes)                           # ...then .prefixes is filled: {'notes/', 'reports/'}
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

## 4. Errors, retries and "don't overwrite" uploads

▶️ Code: [`04_errors_and_retries.py`](04_errors_and_retries.py) · Run: `python lesson-19-google-cloud-python\04_errors_and_retries.py`

Instead of one `ClientError` with a code, Google Cloud raises a **different exception class** for each kind of error, from `google.api_core.exceptions`:

```python
from google.api_core import exceptions

try:
    bucket.blob("does/not/exist.txt").download_as_text()
except exceptions.NotFound:
    ...
```

| Class | HTTP | Typical cause |
|---|---|---|
| `BadRequest` | 400 | invalid value (e.g. an uppercase label) |
| `Unauthorized` | 401 | not signed in / credentials expired |
| `Forbidden` | 403 | no permission, **or the API isn't enabled** |
| `NotFound` | 404 | wrong name, or wrong project |
| `Conflict` | 409 | name already taken; bucket not empty |
| `PreconditionFailed` | 412 | a condition like `if_generation_match` failed |
| `TooManyRequests` | 429 | rate limit (retried automatically) |

They form a family (Lesson 15, inheritance): `NotFound` → `ClientError` → `GoogleAPICallError`. Catch the specific one you can handle; let the rest crash loudly.

**Retries and timeouts** are arguments on every call. The storage library already retries safe operations; you can set the total time budget and the per-request timeout:

```python
from google.cloud.storage.retry import DEFAULT_RETRY

blob = bucket.get_blob(name, retry=DEFAULT_RETRY.with_timeout(30), timeout=10)
```

**Don't overwrite by accident.** Every object has a **generation** number. `if_generation_match=0` means "only if there is no object yet" — safe for reports that must never be replaced:

```python
bucket.blob("reports/final.json").upload_from_string(data, if_generation_match=0)
# the second time: google.api_core.exceptions.PreconditionFailed (412)
```

On real Google Cloud:

```
NotFound   : HTTP 404
NotFound   : that bucket does not exist
exists()   : True / False
NotFound is a ClientError?    True
ClientError is a GoogleAPICallError? True
With retry : got reports/latest.json
Second upload: rejected (412 PreconditionFailed) - the first version is safe
```

(The emulator ignores preconditions, so practice mode prints "accepted - the practice emulator ignores preconditions".)

---

## 5. A Compute Engine VM's life

▶️ Code: [`05_compute_lifecycle.py`](05_compute_lifecycle.py) · Run: `python lesson-19-google-cloud-python\05_compute_lifecycle.py`

**Real project only.** Cost: one `e2-micro` in `us-central1` for a couple of minutes — inside the Free Tier.

**Step 1 — the newest image.** Like AMIs, image names change with every update, so ask for the newest one in an **image family**:

```python
image = compute_v1.ImagesClient().get_from_family(project="debian-cloud", family="debian-12")
```

**Step 2 — describe the VM as objects.** The compute library uses typed request objects instead of dicts — a typo in a field name fails **immediately**, before anything is sent:

```python
instance = compute_v1.Instance(
    name=name,
    machine_type=f"zones/{zone}/machineTypes/e2-micro",
    labels={"created-by": "learner"},
    disks=[compute_v1.AttachedDisk(
        boot=True, auto_delete=True,                       # delete the disk with the VM
        initialize_params=compute_v1.AttachedDiskInitializeParams(
            source_image=image.self_link, disk_size_gb=10,
            disk_type=f"zones/{zone}/diskTypes/pd-standard"),
    )],
    network_interfaces=[compute_v1.NetworkInterface(network="global/networks/default")],
)
```

No `access_configs` in the network interface means **no public IP** — nobody can reach it from the internet.

**Step 3 — operations.** `insert`, `stop`, `start` and `delete` return an **operation** (a long-running job). `.result()` waits until it's done and raises an error if it failed — Google's version of a waiter:

```python
instances.insert(project=project, zone=zone, instance_resource=instance).result(timeout=300)
```

**Step 4 — always delete**, in `finally` (Lesson 12):

```python
try:
    ...  # get status, stop, start
finally:
    instances.delete(project=project, zone=zone, instance=name).result(timeout=300)
```

Example output (image name, VM name and times will differ — creating and deleting take about a minute each):

```
Latest Debian 12 image: debian-12-bookworm-v20261210
Created lesson-19-demo-1797176916 in us-central1-a after 18s
Status RUNNING, internal IP 10.128.0.2
Status TERMINATED (no CPU/RAM charge now, the disk still costs a little)
Status RUNNING again
Deleted lesson-19-demo-1797176916 after 95s - nothing left running
```

⚠️ **Confusing name alert:** a **stopped** Compute Engine VM has the status **`TERMINATED`** — it still exists and can be started again. Deleting is `delete`. (In AWS, "terminated" means deleted!)

| Status | CPU/RAM charge? | Disk charge? | Data kept? |
|---|---|---|---|
| `RUNNING` | ✅ | ✅ | ✅ |
| `TERMINATED` (stopped) | ❌ | ✅ | ✅ |
| deleted | ❌ | ❌ (with `auto_delete=True`) | ❌ gone |

---

## 6. Clean up everything

▶️ Code: [`06_cleanup.py`](06_cleanup.py) · Run: `python lesson-19-google-cloud-python\06_cleanup.py`

Finds the lab bucket (from `output/state.json`) and **every VM labelled `created-by=learner` in every zone**, shows them, asks, then deletes:

```python
request = compute_v1.AggregatedListInstancesRequest(project=project)
for zone_path, scoped in instances.aggregated_list(request=request):   # ALL zones in one call
    for vm in scoped.instances:
        if vm.labels.get("created-by") == "learner":
            ...
```

A bucket must be **empty** before it can be deleted, so the script deletes the blobs first:

Example:

```
Project  : learner-python-482113
Bucket   : learner-04d5c49f4252
VMs      : (none)
Delete all of this? Type 'yes': yes
Deleted 8 object(s) and bucket learner-04d5c49f4252
```

🧹 And when you've finished the course: **IAM & Admin → Settings → Shut down** the learning project — the guaranteed way to remove everything in it.

---

## 7. Real-world example: project inventory

▶️ Code: [`07_real_world_example.py`](07_real_world_example.py) · Run: `python lesson-19-google-cloud-python\07_real_world_example.py`

The Lesson 17 inventory, Google Cloud style: every bucket with its location, storage class and public-access setting (and size, for our own buckets), and **every VM in every zone** — with a single `aggregated_list` call, where AWS needed a loop over regions. The report is saved to your bucket under a dated name.

Example:

```
Project learner-python-482113: 1 bucket(s)
  learner-04d5c49f4252           US-CENTRAL1  STANDARD  public=enforced, 6 objects, 542 B
VMs: 0 total, 0 running
Saved report: gs://learner-04d5c49f4252/inventory/2026/12/13/inventory-154813.json
```

`gs://bucket/name` is the standard way to write a Cloud Storage location (like `s3://` for S3).

### 🌍 Where is this used in real projects?

| Pattern | Real use |
|---|---|
| Cloud Storage buckets | data lakes, ML datasets and models, backups, static website files |
| `public_access_prevention="enforced"` | a standard security rule in most companies |
| `if_generation_match=0` | jobs that must never overwrite results; safe concurrent writers |
| `aggregated_list` | inventories, cost and security audits across all zones |
| labels | cost reports per team/project (billing export groups by label) |
| operations `.result()` | any create/delete step in automation scripts |
| GenAI | **Vertex AI** reads training data and RAG documents from `gs://` paths, and batch predictions write results to Cloud Storage (Phase 4) |

---

## ⚠️ Common mistakes

### 1. No Application Default Credentials
```
google.auth.exceptions.DefaultCredentialsError: Your default credentials were not found. To set up Application Default Credentials, see https://cloud.google.com/docs/authentication/external/set-up-adc for more information.
```
✅ `gcloud auth application-default login`. Note: `gcloud auth login` (CLI) is **not** enough for Python libraries.

### 2. No project
```
OSError: Project was not passed and could not be determined from the environment.
```
✅ `gcloud config set project YOUR_PROJECT_ID`, or `storage.Client(project="...")`, or set `GOOGLE_CLOUD_PROJECT`.

### 3. The API isn't enabled
```
google.api_core.exceptions.Forbidden: 403 ... Compute Engine API has not been used in project ... before or it is disabled. Enable it by visiting https://console.developers.google.com/apis/api/compute.googleapis.com/overview?project=...
```
✅ `gcloud services enable compute.googleapis.com` — then wait a minute.

### 4. Bucket name taken
```
google.api_core.exceptions.Conflict: 409 POST https://storage.googleapis.com/storage/v1/b?project=...: Your previous request to create the named bucket succeeded and you already own it.
```
Or `The requested bucket name is not available` — someone else has it. ✅ Use a random part in the name.

### 5. Deleting a bucket that isn't empty
```
google.api_core.exceptions.Conflict: 409 DELETE https://storage.googleapis.com/storage/v1/b/learner-...: The bucket you tried to delete is not empty.
```
✅ Delete the blobs first (see `06_cleanup.py`).

### 6. Reading `.prefixes` before looping 🔴 (no error, empty result!)
```python
❌ blobs = client.list_blobs(bucket, delimiter="/")
print(blobs.prefixes)            # set()  <- nothing fetched yet
```
✅ Loop over the iterator first (or `list(blobs)`), then read `blobs.prefixes` → `{'a/'}`.

### 7. Signed URLs with your user login
```python
❌ blob.generate_signed_url(version="v4", expiration=300)
```
```
AttributeError: you need a private key to sign credentials.the credentials you are currently using <class '...'> just contains a token. ...
```
✅ Signing needs a **service account**. In production, code running as a service account can sign (with the IAM "sign blob" permission); avoid downloading key files to do it.

### 8. Thinking `TERMINATED` means deleted 🔴 (no error, the disk still costs money!)
✅ In Compute Engine `TERMINATED` = **stopped**. To remove a VM, call `delete`.

### 9. Disks left behind 🔴 (no error, a monthly bill!)
✅ Use `auto_delete=True` on boot disks, and check **Compute Engine → Disks** after cleaning up.

### 10. Service account key files on your laptop 🔴 (no error, a permanent password!)
✅ ADC with your user account on the laptop; attached service accounts in the cloud.

---

## Quick recap

| Task | Code |
|---|---|
| Sign in for Python | `gcloud auth application-default login` |
| Credentials + project | `google.auth.default()` |
| Enable an API | `gcloud services enable compute.googleapis.com` |
| Storage client | `storage.Client(project=...)` |
| Create bucket | `client.create_bucket(client.bucket(name), location="US-CENTRAL1")` |
| Upload | `bucket.blob(name).upload_from_filename(path)` / `.upload_from_string(data, content_type=...)` |
| Download | `blob.download_as_text()` / `.download_to_filename(path)` |
| Info / exists | `bucket.get_blob(name)` (or `None`) / `blob.exists()` |
| List | `client.list_blobs(bucket, prefix=..., delimiter="/")` — pages automatically |
| Don't overwrite | `upload_from_string(..., if_generation_match=0)` |
| Errors | `from google.api_core import exceptions` → `except exceptions.NotFound:` |
| Retry + timeout | `retry=DEFAULT_RETRY.with_timeout(30), timeout=10` |
| Newest image | `ImagesClient().get_from_family(project="debian-cloud", family="debian-12")` |
| Create VM | `InstancesClient().insert(project=, zone=, instance_resource=compute_v1.Instance(...)).result()` |
| Stop / start / delete | `.stop(...)` / `.start(...)` / `.delete(...)` + `.result()` |
| All zones | `aggregated_list(request=compute_v1.AggregatedListInstancesRequest(project=...))` |

---

## 🏋️ Exercises

Run `02_buckets.py` first. Create each file in the `lesson-19-google-cloud-python` folder (the solutions add the lesson folder to `sys.path` so they can `import gcp`). Try first, then check the solution. Finish with `06_cleanup.py`.

### Exercise 1 — Upload a folder, skip what's there 🟢 Easy
Create `ex1_upload_folder.py` with `upload_folder(bucket, folder, prefix)` that uploads `sample_files/` to `backup/`, keeping sub-folders, and **skips** files that already exist in the bucket with the same size. List the bucket **once** (not one call per file). Run it twice:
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
Create `ex2_folder_sizes.py`: object count and size per top-level "folder", biggest first. After Parts 2–4, Part 7 and Exercise 1:
```
backup/          4 objects     465 B
inventory/       1 objects     330 B
reports/         4 objects     275 B
notes/           2 objects     267 B
TOTAL           11 objects    1.3 KB
```
(Compare with Lesson 18's Exercise 2 — same logic, different library.)

✅ Solution: [`solutions/ex2_folder_sizes.py`](solutions/ex2_folder_sizes.py)

### Exercise 3 — Archive reports (a "move") 🟡 Medium
In most buckets, a "move" or "rename" is really **copy + delete** (that's what `bucket.rename_blob()` does behind the scenes). Create `ex3_archive_reports.py` with `archive(bucket, source_prefix, archive_prefix)` that moves everything under `reports/` to `archive/YYYY-MM-DD/reports/` with `bucket.copy_blob(...)` then `blob.delete()`:
```
Moved 4 object(s):
  archive/2026-12-13/reports/2026-12-01-costs.json
  archive/2026-12-13/reports/2026-12-02-costs.json
  archive/2026-12-13/reports/final.json
  archive/2026-12-13/reports/latest.json
Left under reports/: []
```
💡 Turn the iterator into a `list(...)` **before** changing the bucket. `copy_blob` copies inside Google Cloud — nothing is downloaded.

✅ Solution: [`solutions/ex3_archive_reports.py`](solutions/ex3_archive_reports.py)

### Exercise 4 — Check a VM spec before creating it 🟡 Medium
Works **offline** — nothing is created. Create `ex4_vm_spec.py` with:
- `problems_in(name, machine_type, labels)` — returns a list of problems: VM name rules (lowercase letters, digits, `-`, starts with a letter, max 63), machine type must be `e2-micro` or `e2-small`, label keys/values must be lowercase (use `re`), and a required `owner` label.
- `build_vm(...)` — raises `ValueError` with all problems, or returns a `compute_v1.Instance`.
```
OK: report-worker-1, zones/us-central1-a/machineTypes/e2-micro, labels {'owner': 'alex', 'env': 'dev'}, disk 10 GB
Rejected Report_Worker: bad VM name 'Report_Worker' (lowercase letters, digits and -, start with a letter)
Rejected gpu-box: machine type a2-highgpu-1g not allowed (use ['e2-micro', 'e2-small']); bad label key 'Owner'; bad label value 'Alex' for Owner; missing required label 'owner'
```
💡 Checking requests **before** sending them is how teams stop expensive mistakes (like a GPU VM) in automation.

✅ Solution: [`solutions/ex4_vm_spec.py`](solutions/ex4_vm_spec.py)

### Exercise 5 — Multi-cloud backup: Cloud Storage → S3 🔴 Hard
Create `ex5_backup_to_s3.py` that copies every blob in your GCS lab bucket to your **S3 lab bucket from Lesson 18** under `gcs-backup/`, keeping the content type, and **skipping** objects that already exist in S3 with the same size. Read the S3 bucket name from `lesson-18-boto3-s3-ec2/output/state.json`. Run it twice:
```
gs://learner-69a9d094af21  ->  s3://learner-91c1d26655f3/gcs-backup/
Run 1: copied 11 (1.3 KB), skipped 0
Run 2: copied 0 (0 B), skipped 11
In S3 now: 11 object(s), e.g. ['gcs-backup/backup/notes/prompts.txt', 'gcs-backup/backup/notes/runbook.md']
```
Works with both real clouds, or in practice mode with **both** emulators running (moto for S3 + the Cloud Storage emulator). Afterwards, run **both** cleanup scripts.

💡 This is the core of real multi-cloud backup tools — `download_as_bytes()` from one cloud, `put_object()` to the other. (For big files you'd stream instead of loading everything into memory.)

✅ Solution: [`solutions/ex5_backup_to_s3.py`](solutions/ex5_backup_to_s3.py)

---

🧹 **Finished?** `python lesson-19-google-cloud-python\06_cleanup.py` — then glance at **Cloud Storage** and **Compute Engine → VM instances / Disks** in the console.

➡️ **Next:** [Lesson 20](../lesson-20-project-multicloud-sync/) — **Project #3**, the last project of Phase 3: a tool that works with **both** AWS and Google Cloud.
