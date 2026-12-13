# Lesson 18 — boto3 Hands-On: S3 and EC2

🌐 **English** | [हिंदी](README.hi.md)

🎯 **Interview prep:** [Interview questions & answers](interview-questions.md) for this lesson

In Lesson 17 you only **read** from AWS. Now you'll **create, change and delete** real things with the two services almost every cloud project uses:

- **S3** (Simple Storage Service) — stores files ("objects") in "buckets". GenAI projects keep documents for RAG, prompts, model outputs and reports here.
- **EC2** (Elastic Compute Cloud) — virtual servers. You'll launch one, stop it, start it and terminate it from Python.

| # | Topic | File |
|---|---|---|
| — | Shared helpers (bucket name, tags, region) | [`lab.py`](lab.py) |
| 1 | Create your lab bucket | [`01_buckets.py`](01_buckets.py) |
| 2 | Upload and download | [`02_upload_download.py`](02_upload_download.py) |
| 3 | Listing objects, prefixes and "folders" | [`03_list_and_prefixes.py`](03_list_and_prefixes.py) |
| 4 | Presigned URLs | [`04_presigned_urls.py`](04_presigned_urls.py) |
| 5 | An EC2 server's life | [`05_ec2_lifecycle.py`](05_ec2_lifecycle.py) |
| 6 | Clean up everything | [`06_cleanup.py`](06_cleanup.py) |
| 7 | Real-world example: publish and share reports | [`07_real_world_example.py`](07_real_world_example.py) |

---

## 💰 Cost and safety first

| What | Cost | Protection |
|---|---|---|
| S3 bucket with a few KB of files | practically $0 (storage is charged per GB-month) | `06_cleanup.py` deletes it |
| EC2 `t3.micro` for ~2 minutes (Part 5) | about a cent | the script **always** terminates it, even after an error |
| Exercise 5 (two `t3.micro` for ~3 minutes) | a few cents | always terminated at the end |

On the **Free plan** these come out of your credits; nothing is billed. Your **zero-spend budget** (Lesson 17) emails you if anything costs money. And when you finish this lesson:

```powershell
python lesson-18-boto3-s3-ec2\06_cleanup.py
```

> 🧪 **Practice mode** works for the whole lesson — start `moto_server` and set the four `$env:` variables exactly as in [Lesson 17](../lesson-17-aws-boto3-basics/README.md#-practice-mode--a-fake-aws-on-your-computer-optional). The outputs below come from practice mode; on real AWS, waits take longer (a server needs ~15–60 seconds to start or stop).

---

## Setup: give `learner` permission to create things — safely

Your `learner` user only has `ReadOnlyAccess`. Instead of giving it full S3 and EC2 power, add a small **inline policy** that allows exactly what this lesson does — and nothing else:

**IAM** → **Users** → `learner` → **Add permissions** → **Create inline policy** → **JSON** → paste [`learner-policy.json`](learner-policy.json) → name it `learner-s3-ec2` → **Create policy**.

What each part (`Sid`) allows:

| Statement | Allows | Why it's safe |
|---|---|---|
| `S3OnlyLearnerBuckets` | everything in S3 | **only** on buckets named `learner-*` — other buckets can't be touched |
| `LaunchOnlySmallTaggedInstances` | launching servers | **only** `t3.micro` / `t2.micro`, and **only** with the tag `CreatedBy=learner` |
| `LaunchUsesTheseResources` | the image, network and disk a launch needs | needed for `RunInstances` to work at all |
| `TagOnlyWhileLaunching` | adding tags | only **during** launch, so you can't re-tag other servers |
| `ManageOnlyOwnInstances` | start / stop / terminate | **only** servers tagged `CreatedBy=learner` |

Try launching a big `m5.4xlarge` or stopping someone else's server and AWS answers `UnauthorizedOperation`. This is how real teams give developers freedom without risk: **permissions limited by name, size and tags**.

💡 The `ReadOnlyAccess` from Lesson 17 still covers all the `describe…` / `list…` / `get…` calls.

---

## How the scripts work together — `lab.py`

Every script imports a small helper module, [`lab.py`](lab.py) (Lesson 13):

| Helper | What it does |
|---|---|
| `lab.region()` | your default region, or a clear message if none is set |
| `lab.bucket_name()` | the lab bucket created by `01_buckets.py` (stored in `output/state.json`) |
| `lab.save_state(...)` / `lab.forget(...)` | remember / forget a resource, so `06_cleanup.py` can find leftovers |
| `lab.LEARNER_TAGS` | `[{"Key": "CreatedBy", "Value": "learner"}]` — put on everything we create |
| `lab.create_bucket(...)` | handles the `us-east-1` special case (Part 1) |
| `lab.human_size(...)` | `1250` → `1.2 KB` |

Run the parts **in order**, starting with `01_buckets.py`.

---

## 1. Create your lab bucket

▶️ Code: [`01_buckets.py`](01_buckets.py) · Run: `python lesson-18-boto3-s3-ec2\01_buckets.py`

A **bucket** is a container for files. Its name must be **unique across all AWS accounts in the world**, 3–63 characters, lowercase letters, numbers, `-` and `.` only. So we add a random part:

```python
def new_bucket_name() -> str:
    return f"learner-{uuid.uuid4().hex[:12]}"          # e.g. learner-9b17f1b93094
```

Creating it has one famous quirk:

```python
def create_bucket(s3, name, region_name):
    if region_name == "us-east-1":
        s3.create_bucket(Bucket=name)                  # the one region with NO LocationConstraint
    else:
        s3.create_bucket(Bucket=name, CreateBucketConfiguration={"LocationConstraint": region_name})
```

The script also **tags** the bucket and checks that it's **private**. Since 2023, every new bucket has **Block Public Access** turned on — leave it that way. On real AWS you'll see all four settings as `True`:

```
Created bucket: learner-9b17f1b93094 in ap-south-1
Block public access: True  {'BlockPublicAcls': True, 'IgnorePublicAcls': True, 'BlockPublicPolicy': True, 'RestrictPublicBuckets': True}
Bucket region: ap-south-1
Your learner buckets: ['learner-9b17f1b93094']
```

(In practice mode, moto doesn't report this setting and the script says so instead.)

The name is saved in `output/state.json`, so running the script again reuses the same bucket instead of creating a new one.

---

## 2. Upload and download

▶️ Code: [`02_upload_download.py`](02_upload_download.py) · Run: `python lesson-18-boto3-s3-ec2\02_upload_download.py`

In S3, a file is an **object**, and its full name is its **key** (like `notes/runbook.md`).

| Method | Use it for |
|---|---|
| `upload_file(path, bucket, key)` | a **file on disk** → S3 (large files are split into parts automatically) |
| `put_object(Bucket=, Key=, Body=)` | **data in Python** (bytes) → S3 |
| `head_object(Bucket=, Key=)` | size, type, metadata — **without** downloading |
| `get_object(Bucket=, Key=)["Body"].read()` | S3 → **bytes in Python** |
| `download_file(bucket, key, path)` | S3 → a **file on disk** |

```python
s3.put_object(Bucket=bucket, Key="reports/latest.json",
              Body=json.dumps(report).encode("utf-8"),
              ContentType="application/json",
              Metadata={"created-by": "lesson-18"})

obj = s3.get_object(Bucket=bucket, Key="reports/latest.json")
data = json.loads(obj["Body"].read())        # Body is a stream: read() gives bytes
```

```
Uploaded notes/runbook.md
Put reports/latest.json
Size 63 bytes, type application/json, metadata {'created-by': 'lesson-18'}
Downloaded into Python: {'service': 'payments', 'errors': 3, 'status': 'investigating'}
Downloaded to output/downloads/runbook.md: # Runbook: payments timeouts
```

💡 Always set **`ContentType`**. Browsers and other tools use it to decide how to open the file; without it, S3 stores `binary/octet-stream` and a link to your report downloads instead of opening.

---

## 3. Listing objects, prefixes and "folders"

▶️ Code: [`03_list_and_prefixes.py`](03_list_and_prefixes.py) · Run: `python lesson-18-boto3-s3-ec2\03_list_and_prefixes.py`

**S3 has no real folders.** `reports/2026-12-01-costs.json` is one flat key that happens to contain `/`. The console *shows* folders by grouping keys with the same **prefix**.

```python
key = path.relative_to(samples).as_posix()     # "reports/2026-12-01-costs.json" - "/" even on Windows
```

`list_objects_v2` returns at most **1,000 keys per call** — always use the paginator (Lesson 17):

```python
paginator = s3.get_paginator("list_objects_v2")
for page in paginator.paginate(Bucket=bucket, Prefix="reports/"):
    for obj in page.get("Contents", []):       # no "Contents" key at all when nothing matches!
        print(obj["Key"], obj["Size"])
```

With `Delimiter="/"`, S3 groups keys into "folders" for you (`CommonPrefixes`):

```
  notes/prompts.txt                            92 B  2026-12-13 15:24
  notes/runbook.md                            175 B  2026-12-13 15:24
  reports/2026-12-01-costs.json               100 B  2026-12-13 15:24
  reports/2026-12-02-costs.json                98 B  2026-12-13 15:24
  reports/latest.json                          63 B  2026-12-13 15:24
Total: 528 B
Prefix 'reports/': ['reports/2026-12-01-costs.json', 'reports/2026-12-02-costs.json', 'reports/latest.json']
Top level: folders ['notes/', 'reports/'], files []
```

---

## 4. Presigned URLs

▶️ Code: [`04_presigned_urls.py`](04_presigned_urls.py) · Run: `python lesson-18-boto3-s3-ec2\04_presigned_urls.py`

Your bucket is private, so a plain URL gets `403 Forbidden`. A **presigned URL** is a link signed with **your** credentials that works for anyone who has it — but only for one object, one action, and a limited time:

```python
url = s3.generate_presigned_url("get_object",
                                Params={"Bucket": bucket, "Key": "notes/runbook.md"},
                                ExpiresIn=300)             # 5 minutes
```

It works the other way too — a presigned **PUT** lets someone **upload** one file without any AWS access:

```python
upload_url = s3.generate_presigned_url("put_object",
                                       Params={"Bucket": bucket, "Key": "uploads/feedback.txt",
                                               "ContentType": "text/plain"},
                                       ExpiresIn=300)
requests.put(upload_url, data=b"...", headers={"Content-Type": "text/plain"})   # must match
```

```
Plain URL     -> HTTP 403
Presigned URL -> http://127.0.0.1:5000/learner-9b17f1b93094/notes/runbook.md?X-Amz-Algo...
Download with it -> HTTP 200: # Runbook: payments timeouts
Upload with presigned PUT -> HTTP 200
Now in bucket: 27 bytes
```

💡 Creating the URL makes **no call to AWS** — boto3 just signs it on your computer. That's why it never fails, even for a key that doesn't exist; the error only appears when someone uses it.

⚠️ A presigned URL is like a temporary key: **anyone** who has it can use it until it expires. Keep `ExpiresIn` short. Also, a URL can't outlive the credentials that signed it — with `aws login` credentials, it stops working when your session ends.

---

## 5. An EC2 server's life

▶️ Code: [`05_ec2_lifecycle.py`](05_ec2_lifecycle.py) · Run: `python lesson-18-boto3-s3-ec2\05_ec2_lifecycle.py`

**Step 1 — find the image (AMI).** An AMI is the disk image a server boots from. Its ID is different in every region and changes with every update, so **never hard-code it**. AWS publishes the latest IDs as public SSM parameters:

```python
AMI_PARAMETER = "/aws/service/ami-amazon-linux-latest/al2023-ami-kernel-default-x86_64"
image_id = ssm.get_parameter(Name=AMI_PARAMETER)["Parameter"]["Value"]
```

**Step 2 — launch, with tags.** Tags are added *during* launch (our policy requires it):

```python
response = ec2.run_instances(
    ImageId=image_id, InstanceType="t3.micro", MinCount=1, MaxCount=1,
    TagSpecifications=[{"ResourceType": "instance",
                        "Tags": lab.LEARNER_TAGS + [{"Key": "Name", "Value": "lesson-18-demo"}]}],
)
instance_id = response["Instances"][0]["InstanceId"]
```

No network settings are given, so AWS uses your region's **default VPC**. No key pair and no open ports — nobody can log in to it, which is fine: we only want to see its life cycle.

**Step 3 — wait properly.** `run_instances` returns at once, with the state `pending`. A **waiter** polls `describe_instances` for you until the state is reached, and raises an error if it takes too long:

```python
ec2.get_waiter("instance_running").wait(InstanceIds=[instance_id])
```

**Step 4 — always clean up.** The whole life cycle is inside `try`/`finally` (Lesson 12), so the server is terminated **even if something fails** in between:

```python
try:
    ...  # wait, stop, start
finally:
    ec2.terminate_instances(InstanceIds=[instance_id])
    ec2.get_waiter("instance_terminated").wait(InstanceIds=[instance_id])
```

```
Latest Amazon Linux 2023 image in ap-south-1: ami-0717b6e82876e98bf
Launched i-caf70a2fb6b3115f2 (state: pending)
Running after 0s - private IP 10.226.173.66, zone ap-south-1a
Stopped  (no compute charge now, but its disk still costs a little)
Started again
Terminated i-caf70a2fb6b3115f2 after 0s - nothing left running
```

(In practice mode everything is instant; on AWS expect about 1–2 minutes in total.)

| State | Compute charge? | Disk charge? | Data kept? |
|---|---|---|---|
| `running` | ✅ yes | ✅ yes | ✅ |
| `stopped` | ❌ no | ✅ yes | ✅ |
| `terminated` | ❌ no | ❌ no | ❌ **gone forever** |

---

## 6. Clean up everything

▶️ Code: [`06_cleanup.py`](06_cleanup.py) · Run: `python lesson-18-boto3-s3-ec2\06_cleanup.py`

A good cloud script comes with its **undo**. This one finds the lab bucket (from `state.json`) and **every** server tagged `CreatedBy=learner` that isn't terminated yet, shows them, and asks before deleting:

```
Region   : ap-south-1
Bucket   : learner-9b17f1b93094
Instances: (none)
Delete all of this? Type 'yes': yes
Deleted 12 object(s) and bucket learner-9b17f1b93094
```

Two S3 rules it handles:

1. A bucket must be **empty** before `delete_bucket` works.
2. `delete_objects` deletes up to **1,000 keys** per call — exactly one page of `list_objects_v2`, so one call per page.

Finding servers **by tag** (not by an ID saved somewhere) means it also catches servers left behind by a script that crashed. Add `--yes` to skip the question (useful in automation).

---

## 7. Real-world example: publish and share reports

▶️ Code: [`07_real_world_example.py`](07_real_world_example.py) · Run: `python lesson-18-boto3-s3-ec2\07_real_world_example.py`

The Project #2 log analyzer writes `report.md` and `summary.json`. In real life a job like that runs on a schedule and **publishes** its results. This script shows the pattern:

| Step | Code | Why |
|---|---|---|
| Dated keys | `reports/shop-platform/2026/12/13/152413/report.md` | organised; "all of December" is one prefix |
| Content types | `text/markdown; charset=utf-8`, `application/json` | links open correctly |
| Metadata | `Metadata={"project": project}` | search/filter later without opening files |
| Lifecycle rule | `Expiration: {"Days": 30}` on prefix `reports/` | **S3 deletes old reports itself** — storage never grows forever |
| Share link | presigned URL, 1 hour | send to Slack/email without making anything public |
| Retries | `Config(retries={"mode": "standard", ...})` | scheduled jobs must survive throttling |

```
Published under reports/shop-platform/2026/12/13/152413/
Lifecycle rule: delete-reports-after-30-days (Enabled)
Share link (1 hour): http://127.0.0.1:5000/learner-9b17f1b93094/reports/shop-platform/2026/...
  reports/shop-platform/2026/12/13/152413/summary.json  97 B
```

### 🌍 Where is this used in real projects?

| Pattern | Real use |
|---|---|
| upload / download | datasets, ML models, backups, build artifacts |
| prefixes | `raw/`, `processed/`, `reports/YYYY/MM/DD/` data layouts |
| presigned GET | "download your invoice", sharing reports, letting a browser show a private image |
| presigned PUT | users upload files **directly** to S3 from a web/mobile app — your server never handles the bytes |
| lifecycle rules | delete or move old logs to cheaper storage automatically |
| tag-based permissions | sandboxes where developers can only touch their own resources |
| launch → wait → terminate | CI test environments, batch jobs, GPU jobs that must not be left running |
| GenAI | S3 holds the documents for **RAG** and the inputs/outputs of **Bedrock batch jobs** (Phase 4) |

---

## ⚠️ Common mistakes

### 1. The `us-east-1` / location mix-up
```python
❌ s3 = boto3.client("s3", region_name="ap-south-1")
s3.create_bucket(Bucket="learner-abc")           # no LocationConstraint outside us-east-1
```
```
botocore.exceptions.ClientError: An error occurred (IllegalLocationConstraintException) when calling the CreateBucket operation: The unspecified location constraint is incompatible for the region specific endpoint this request was sent to.
```
And the opposite — giving `LocationConstraint="us-east-1"`:
```
botocore.exceptions.ClientError: An error occurred (InvalidLocationConstraint) when calling the CreateBucket operation: The specified location-constraint is not valid
```
✅ Use a helper like `lab.create_bucket()`.

### 2. A bucket name that's taken or invalid
```
botocore.exceptions.ClientError: An error occurred (BucketAlreadyExists) when calling the CreateBucket operation: The requested bucket name is not available. ...
botocore.exceptions.ClientError: An error occurred (InvalidBucketName) when calling the CreateBucket operation: The specified bucket is not valid.
```
✅ Lowercase, no `_`, and a random part: `learner-9b17f1b93094`. (`BucketAlreadyOwnedByYou` means **you** already created it.)

### 3. Downloading into a folder that doesn't exist
```python
❌ s3.download_file(bucket, "a.txt", "no_such_folder/a.txt")
```
```
FileNotFoundError: [Errno 2] No such file or directory: 'no_such_folder/a.txt.54ac5eAb'
```
✅ `target.parent.mkdir(parents=True, exist_ok=True)` first. (boto3 downloads to a temporary name, then renames it — that's the odd suffix.)

### 4. Mixing up the argument order
```python
❌ s3.upload_file(bucket, "report.md", "local/report.md")      # bucket first? No!
```
```
FileNotFoundError: [Errno 2] No such file or directory: 'learner-err'
```
✅ `upload_file(local_path, bucket, key)` and `download_file(bucket, key, local_path)` — the **local** path is first for upload and last for download. Use keyword arguments when unsure: `upload_file(Filename=..., Bucket=..., Key=...)`.

### 5. A key that doesn't exist
```
botocore.exceptions.ClientError: An error occurred (404) when calling the HeadObject operation: Not Found
botocore.exceptions.ClientError: An error occurred (NoSuchKey) when calling the GetObject operation: The specified key does not exist.
```
✅ Keys are exact and case-sensitive: `Reports/a.json` ≠ `reports/a.json`. `download_file` reports `404` (it calls `HeadObject` first); `get_object` reports `NoSuchKey`.

### 6. Deleting a bucket that isn't empty
```
botocore.exceptions.ClientError: An error occurred (BucketNotEmpty) when calling the DeleteBucket operation: The bucket you tried to delete is not empty
```
✅ Delete all objects first (see `06_cleanup.py`).

### 7. Not permitted by the policy
```
botocore.exceptions.ClientError: An error occurred (UnauthorizedOperation) when calling the RunInstances operation: You are not authorized to perform this operation. ...
```
✅ That's the policy working (e.g. you asked for `t3.large`, or forgot the `CreatedBy` tag). Use `DryRun=True` to test permissions without launching anything (Exercise 5).

### 8. Forgetting to terminate 🔴 (no error, a bill every hour!)
```python
❌ ec2.run_instances(...)        # ...and the script ends, or crashes
```
✅ `try`/`finally` + `terminate_instances`, tags on everything, a clean-up script, and a budget alert.

### 9. Making a bucket public to share one file 🔴 (no error, data leak!)
✅ Keep Block Public Access on. Share with a short **presigned URL** instead.

### 10. Sleeping instead of waiting 🔴 (no error, flaky script!)
```python
❌ time.sleep(30)                 # maybe enough, maybe not
```
✅ `ec2.get_waiter("instance_running").wait(InstanceIds=[...])` — waits exactly as long as needed and fails clearly on timeout.

---

## Quick recap

| Task | Code |
|---|---|
| Create bucket | `s3.create_bucket(Bucket=n, CreateBucketConfiguration={"LocationConstraint": r})` (none in us-east-1) |
| Upload file / data | `s3.upload_file(path, bucket, key)` / `s3.put_object(Bucket=, Key=, Body=, ContentType=)` |
| Info without download | `s3.head_object(Bucket=, Key=)` |
| Read / download | `s3.get_object(...)["Body"].read()` / `s3.download_file(bucket, key, path)` |
| List | `s3.get_paginator("list_objects_v2").paginate(Bucket=, Prefix=)` + `page.get("Contents", [])` |
| "Folders" | `Delimiter="/"` → `CommonPrefixes` |
| Share / let upload | `s3.generate_presigned_url("get_object" / "put_object", Params=..., ExpiresIn=300)` |
| Auto-delete old data | `s3.put_bucket_lifecycle_configuration(...)` |
| Delete bucket | `delete_objects` (≤ 1,000 per call) → `delete_bucket` |
| Latest AMI | `ssm.get_parameter(Name="/aws/service/ami-amazon-linux-latest/...")` |
| Launch with tags | `ec2.run_instances(..., TagSpecifications=[...])` |
| Wait | `ec2.get_waiter("instance_running" / "instance_stopped" / "instance_terminated").wait(...)` |
| Stop / start / terminate | `ec2.stop_instances` / `start_instances` / `terminate_instances(InstanceIds=[...])` |
| Test permissions | `DryRun=True` → `ClientError` code `DryRunOperation` = allowed |
| Always clean up | `try` … `finally: terminate_instances(...)` + `06_cleanup.py` |

---

## 🏋️ Exercises

Run `01_buckets.py` first. Create each file inside the `lesson-18-boto3-s3-ec2` folder (the solutions add the lesson folder to `sys.path` so they can `import lab`). Try first, then check the solution. When you're done, run `06_cleanup.py`.

### Exercise 1 — Upload a whole folder 🟢 Easy
Create `ex1_upload_folder.py` with `upload_folder(s3, folder, bucket, prefix)` that uploads every file under `sample_files/` to `backup/sample_files/...`, keeping the sub-folders and setting each file's `ContentType` with `mimetypes.guess_type()` (fallback `application/octet-stream`):
```
  backup/sample_files/notes/prompts.txt                text/plain
  backup/sample_files/notes/runbook.md                 text/markdown
  backup/sample_files/reports/2026-12-01-costs.json    application/json
  backup/sample_files/reports/2026-12-02-costs.json    application/json
Uploaded 4 files
```
✅ Solution: [`solutions/ex1_upload_folder.py`](solutions/ex1_upload_folder.py)

### Exercise 2 — Folder sizes 🟢 Easy
Create `ex2_folder_sizes.py`. Using the paginator, add up the object count and size per **top-level "folder"** (the part of the key before the first `/`), biggest first. After Parts 1–4, Part 7 and Exercise 1:
```
backup/          4 objects     465 B
reports/         5 objects     425 B
notes/           2 objects     267 B
uploads/         1 objects      27 B
TOTAL           12 objects    1.2 KB
```
✅ Solution: [`solutions/ex2_folder_sizes.py`](solutions/ex2_folder_sizes.py)

### Exercise 3 — Download a prefix, skip what you have 🟡 Medium
Create `ex3_download_prefix.py` with `download_prefix(s3, bucket, prefix, target)` that downloads every object under `reports/` into `output/synced_reports/`, keeping sub-folders, and **skips** a file when a local copy with the same size already exists. Run it twice:
```
Run 1: downloaded 5, skipped 0 (already up to date)
Run 2: downloaded 0, skipped 5 (already up to date)
```
💡 This is the idea behind `aws s3 sync`.

✅ Solution: [`solutions/ex3_download_prefix.py`](solutions/ex3_download_prefix.py)

### Exercise 4 — A presigned upload with a size check 🟡 Medium
Create `ex4_presigned_upload.py`. Make presigned PUT links for `uploads/small.txt` (14 bytes) and `uploads/big.txt` (5,000 bytes), upload both with `requests.put`, then check each with `head_object`: keep files up to 1,024 bytes, **delete** bigger ones:
```
PUT small.txt: HTTP 200 -> uploads/small.txt: 14 bytes - accepted
PUT big.txt: HTTP 200 -> uploads/big.txt: 5000 bytes - too big, deleted
```
💡 A presigned PUT can't limit the size — that's why real apps check after upload (or use a presigned **POST**, which can).

✅ Solution: [`solutions/ex4_presigned_upload.py`](solutions/ex4_presigned_upload.py)

### Exercise 5 — Stop dev servers, dry run first 🔴 Hard
Many teams stop **dev** servers every evening to save money. Create `ex5_stop_dev_servers.py`:
- Launch two `t3.micro` servers tagged `Environment=dev` and `Environment=prod` (plus `lab.LEARNER_TAGS`).
- `running_with_env(env)` — find **running** learner servers with that `Environment` tag, using `Filters`.
- `stop_servers(ids, dry_run)` — call `stop_instances(..., DryRun=dry_run)`. With `DryRun=True` AWS doesn't stop anything; it answers with a `ClientError` whose code is `DryRunOperation` if you **would** be allowed (or `UnauthorizedOperation` if not).
- Do a dry run, then the real stop, and check that only `prod` is still running.
- **Terminate both** in `finally`.
```
Launched test servers: ['i-291610cee7ca1010c', 'i-938f81848fe9ba63e']
1) dry run OK - would stop ['i-291610cee7ca1010c']
2) stopped ['i-291610cee7ca1010c']
3) still running: dev=[], prod=1 server(s)
Cleaned up: terminated ['i-291610cee7ca1010c', 'i-938f81848fe9ba63e']
```
Cost on real AWS: two `t3.micro` for a few minutes — a few cents.

✅ Solution: [`solutions/ex5_stop_dev_servers.py`](solutions/ex5_stop_dev_servers.py)

---

🧹 **Finished?** `python lesson-18-boto3-s3-ec2\06_cleanup.py` — then check the EC2 and S3 consoles once yourself. Trust, but verify.

➡️ **Next:** [Lesson 19](../lesson-19-google-cloud-python/) — the same ideas on **Google Cloud**: Cloud Storage and Compute Engine with the Google Cloud Python libraries.
