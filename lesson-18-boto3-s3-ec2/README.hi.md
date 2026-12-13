# Lesson 18 — boto3 Hands-On: S3 और EC2

🌐 [English](README.md) | **हिंदी**

🎯 **Interview prep:** इस lesson के [Interview questions & answers](interview-questions.hi.md)

Lesson 17 में आपने AWS से सिर्फ़ **read** किया। अब आप उन दो services के साथ real चीज़ें **create, change और delete** करेंगे, जो लगभग हर cloud project use करता है:

- **S3** (Simple Storage Service) — files ("objects") को "buckets" में store करता है। GenAI projects RAG के documents, prompts, model outputs और reports यहीं रखते हैं।
- **EC2** (Elastic Compute Cloud) — virtual servers। आप Python से एक server launch, stop, start और terminate करेंगे।

| # | Topic | File |
|---|---|---|
| — | Shared helpers (bucket name, tags, region) | [`lab.py`](lab.py) |
| 1 | अपना lab bucket बनाओ | [`01_buckets.py`](01_buckets.py) |
| 2 | Upload और download | [`02_upload_download.py`](02_upload_download.py) |
| 3 | Objects list करना, prefixes और "folders" | [`03_list_and_prefixes.py`](03_list_and_prefixes.py) |
| 4 | Presigned URLs | [`04_presigned_urls.py`](04_presigned_urls.py) |
| 5 | एक EC2 server की life | [`05_ec2_lifecycle.py`](05_ec2_lifecycle.py) |
| 6 | सब कुछ clean up करो | [`06_cleanup.py`](06_cleanup.py) |
| 7 | Real-world example: reports publish और share करना | [`07_real_world_example.py`](07_real_world_example.py) |

---

## 💰 पहले cost और safety

| क्या | Cost | Protection |
|---|---|---|
| कुछ KB files वाला S3 bucket | practically $0 (storage per GB-month charge होता है) | `06_cleanup.py` इसे delete करता है |
| EC2 `t3.micro` लगभग 2 minutes (Part 5) | लगभग एक cent | script इसे **हमेशा** terminate करती है, error के बाद भी |
| Exercise 5 (दो `t3.micro` लगभग 3 minutes) | कुछ cents | end में हमेशा terminate |

**Free plan** पर ये आपके credits से कटते हैं; कोई bill नहीं आता। आपका **zero-spend budget** (Lesson 17) कुछ भी cost होने पर email करता है। और lesson खत्म होने पर:

```powershell
python lesson-18-boto3-s3-ec2\06_cleanup.py
```

> 🧪 **Practice mode** पूरे lesson के लिए चलता है — `moto_server` start करो और चारों `$env:` variables बिल्कुल [Lesson 17](../lesson-17-aws-boto3-basics/README.hi.md) जैसे set करो। नीचे के outputs practice mode के हैं; real AWS पर waits ज़्यादा लंबे होते हैं (server को start या stop होने में लगभग 15–60 seconds लगते हैं)।

---

## Setup: `learner` को चीज़ें create करने की permission दो — safely

आपके `learner` user के पास सिर्फ़ `ReadOnlyAccess` है। उसे पूरी S3 और EC2 power देने की जगह, एक छोटी **inline policy** add करो जो exactly वही allow करती है जो यह lesson करता है — और कुछ नहीं:

**IAM** → **Users** → `learner` → **Add permissions** → **Create inline policy** → **JSON** → [`learner-policy.json`](learner-policy.json) paste करो → name `learner-s3-ec2` → **Create policy**।

हर part (`Sid`) क्या allow करता है:

| Statement | Allow करता है | Safe क्यों है |
|---|---|---|
| `S3OnlyLearnerBuckets` | S3 में सब कुछ | **सिर्फ़** `learner-*` नाम वाले buckets पर — दूसरे buckets छू भी नहीं सकते |
| `LaunchOnlySmallTaggedInstances` | servers launch करना | **सिर्फ़** `t3.micro` / `t2.micro`, और **सिर्फ़** `CreatedBy=learner` tag के साथ |
| `LaunchUsesTheseResources` | launch को चाहिए image, network और disk | इसके बिना `RunInstances` चलता ही नहीं |
| `TagOnlyWhileLaunching` | tags add करना | सिर्फ़ launch **के दौरान**, ताकि दूसरे servers को re-tag न कर सको |
| `ManageOnlyOwnInstances` | start / stop / terminate | **सिर्फ़** `CreatedBy=learner` tag वाले servers |

बड़ा `m5.4xlarge` launch करने या किसी और का server stop करने की कोशिश करो, तो AWS `UnauthorizedOperation` जवाब देता है। Real teams developers को बिना risk के freedom ऐसे ही देती हैं: **name, size और tags से limited permissions**।

💡 Lesson 17 का `ReadOnlyAccess` अब भी सारी `describe…` / `list…` / `get…` calls cover करता है।

---

## Scripts साथ में कैसे काम करती हैं — `lab.py`

हर script एक छोटा helper module, [`lab.py`](lab.py), import करती है (Lesson 13):

| Helper | क्या करता है |
|---|---|
| `lab.region()` | आपका default region, या set न हो तो clear message |
| `lab.bucket_name()` | `01_buckets.py` से बना lab bucket (`output/state.json` में stored) |
| `lab.save_state(...)` / `lab.forget(...)` | किसी resource को याद रखना / भूलना, ताकि `06_cleanup.py` बचा हुआ सामान ढूँढ सके |
| `lab.LEARNER_TAGS` | `[{"Key": "CreatedBy", "Value": "learner"}]` — हमारी बनाई हर चीज़ पर लगता है |
| `lab.create_bucket(...)` | `us-east-1` वाला special case handle करता है (Part 1) |
| `lab.human_size(...)` | `1250` → `1.2 KB` |

Parts **order में** run करो, `01_buckets.py` से शुरू करके।

---

## 1. अपना lab bucket बनाओ

▶️ Code: [`01_buckets.py`](01_buckets.py) · Run: `python lesson-18-boto3-s3-ec2\01_buckets.py`

**Bucket** files का container है। इसका name **दुनिया के सारे AWS accounts में unique** होना चाहिए, 3–63 characters, सिर्फ़ lowercase letters, numbers, `-` और `.`। इसलिए हम एक random part जोड़ते हैं:

```python
def new_bucket_name() -> str:
    return f"learner-{uuid.uuid4().hex[:12]}"          # जैसे learner-9b17f1b93094
```

इसे बनाने में एक famous quirk है:

```python
def create_bucket(s3, name, region_name):
    if region_name == "us-east-1":
        s3.create_bucket(Bucket=name)                  # अकेला region जिसमें LocationConstraint नहीं देते
    else:
        s3.create_bucket(Bucket=name, CreateBucketConfiguration={"LocationConstraint": region_name})
```

Script bucket को **tag** भी करती है और check करती है कि वो **private** है। 2023 से हर नए bucket में **Block Public Access** on होता है — इसे ऐसे ही रहने दो। Real AWS पर चारों settings `True` दिखेंगी:

```
Created bucket: learner-9b17f1b93094 in ap-south-1
Block public access: True  {'BlockPublicAcls': True, 'IgnorePublicAcls': True, 'BlockPublicPolicy': True, 'RestrictPublicBuckets': True}
Bucket region: ap-south-1
Your learner buckets: ['learner-9b17f1b93094']
```

(Practice mode में moto यह setting report नहीं करता, और script यही बता देती है।)

Name `output/state.json` में save होता है, इसलिए script फिर से run करने पर नया bucket बनाने की जगह वही bucket reuse होता है।

---

## 2. Upload और download

▶️ Code: [`02_upload_download.py`](02_upload_download.py) · Run: `python lesson-18-boto3-s3-ec2\02_upload_download.py`

S3 में file को **object** कहते हैं, और उसका पूरा name उसकी **key** है (जैसे `notes/runbook.md`)।

| Method | किसके लिए |
|---|---|
| `upload_file(path, bucket, key)` | **disk पर file** → S3 (बड़ी files automatically parts में बँट जाती हैं) |
| `put_object(Bucket=, Key=, Body=)` | **Python में data** (bytes) → S3 |
| `head_object(Bucket=, Key=)` | size, type, metadata — download **किए बिना** |
| `get_object(Bucket=, Key=)["Body"].read()` | S3 → **Python में bytes** |
| `download_file(bucket, key, path)` | S3 → **disk पर file** |

```python
s3.put_object(Bucket=bucket, Key="reports/latest.json",
              Body=json.dumps(report).encode("utf-8"),
              ContentType="application/json",
              Metadata={"created-by": "lesson-18"})

obj = s3.get_object(Bucket=bucket, Key="reports/latest.json")
data = json.loads(obj["Body"].read())        # Body एक stream है: read() bytes देता है
```

```
Uploaded notes/runbook.md
Put reports/latest.json
Size 63 bytes, type application/json, metadata {'created-by': 'lesson-18'}
Downloaded into Python: {'service': 'payments', 'errors': 3, 'status': 'investigating'}
Downloaded to output/downloads/runbook.md: # Runbook: payments timeouts
```

💡 **`ContentType`** हमेशा set करो। Browsers और दूसरे tools इसी से तय करते हैं कि file कैसे खोलें; इसके बिना S3 `binary/octet-stream` store करता है और आपकी report का link खुलने की जगह download हो जाता है।

---

## 3. Objects list करना, prefixes और "folders"

▶️ Code: [`03_list_and_prefixes.py`](03_list_and_prefixes.py) · Run: `python lesson-18-boto3-s3-ec2\03_list_and_prefixes.py`

**S3 में असली folders नहीं होते।** `reports/2026-12-01-costs.json` एक flat key है जिसमें बस `/` है। Console same **prefix** वाली keys को group करके folders *दिखाता* है।

```python
key = path.relative_to(samples).as_posix()     # "reports/2026-12-01-costs.json" - Windows पर भी "/"
```

`list_objects_v2` एक call में ज़्यादा से ज़्यादा **1,000 keys** return करता है — हमेशा paginator use करो (Lesson 17):

```python
paginator = s3.get_paginator("list_objects_v2")
for page in paginator.paginate(Bucket=bucket, Prefix="reports/"):
    for obj in page.get("Contents", []):       # कुछ match न हो तो "Contents" key होती ही नहीं!
        print(obj["Key"], obj["Size"])
```

`Delimiter="/"` के साथ S3 keys को आपके लिए "folders" में group करता है (`CommonPrefixes`):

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

आपका bucket private है, इसलिए plain URL पर `403 Forbidden` मिलता है। **Presigned URL** एक link है जो **आपके** credentials से signed है और जिसके पास भी हो उसके लिए काम करता है — पर सिर्फ़ एक object, एक action, और limited time के लिए:

```python
url = s3.generate_presigned_url("get_object",
                                Params={"Bucket": bucket, "Key": "notes/runbook.md"},
                                ExpiresIn=300)             # 5 minutes
```

यह उल्टी तरफ़ भी काम करता है — presigned **PUT** किसी को बिना AWS access के एक file **upload** करने देता है:

```python
upload_url = s3.generate_presigned_url("put_object",
                                       Params={"Bucket": bucket, "Key": "uploads/feedback.txt",
                                               "ContentType": "text/plain"},
                                       ExpiresIn=300)
requests.put(upload_url, data=b"...", headers={"Content-Type": "text/plain"})   # match होना चाहिए
```

```
Plain URL     -> HTTP 403
Presigned URL -> http://127.0.0.1:5000/learner-9b17f1b93094/notes/runbook.md?X-Amz-Algo...
Download with it -> HTTP 200: # Runbook: payments timeouts
Upload with presigned PUT -> HTTP 200
Now in bucket: 27 bytes
```

💡 URL बनाने में AWS को **कोई call नहीं होती** — boto3 बस आपके computer पर उसे sign करता है। इसीलिए यह कभी fail नहीं होता, न होने वाली key के लिए भी; error तभी आता है जब कोई उसे use करता है।

⚠️ Presigned URL एक temporary key जैसा है: जिसके पास भी है, **कोई भी** expire होने तक उसे use कर सकता है। `ExpiresIn` short रखो। साथ ही, URL उन credentials से ज़्यादा नहीं चल सकता जिनसे वो signed है — `aws login` credentials के साथ, आपका session खत्म होते ही वो काम करना बंद कर देता है।

---

## 5. एक EC2 server की life

▶️ Code: [`05_ec2_lifecycle.py`](05_ec2_lifecycle.py) · Run: `python lesson-18-boto3-s3-ec2\05_ec2_lifecycle.py`

**Step 1 — image (AMI) ढूँढो।** AMI वो disk image है जिससे server boot होता है। इसकी ID हर region में अलग होती है और हर update के साथ बदलती है, इसलिए **इसे कभी hard-code मत करो**। AWS latest IDs public SSM parameters के रूप में publish करता है:

```python
AMI_PARAMETER = "/aws/service/ami-amazon-linux-latest/al2023-ami-kernel-default-x86_64"
image_id = ssm.get_parameter(Name=AMI_PARAMETER)["Parameter"]["Value"]
```

**Step 2 — tags के साथ launch करो।** Tags launch *के दौरान* add होते हैं (हमारी policy यह ज़रूरी बनाती है):

```python
response = ec2.run_instances(
    ImageId=image_id, InstanceType="t3.micro", MinCount=1, MaxCount=1,
    TagSpecifications=[{"ResourceType": "instance",
                        "Tags": lab.LEARNER_TAGS + [{"Key": "Name", "Value": "lesson-18-demo"}]}],
)
instance_id = response["Instances"][0]["InstanceId"]
```

कोई network settings नहीं दीं, इसलिए AWS आपके region का **default VPC** use करता है। न key pair, न open ports — कोई इसमें log in नहीं कर सकता, जो ठीक है: हमें बस इसका life cycle देखना है।

**Step 3 — सही तरह wait करो।** `run_instances` तुरंत return करता है, state `pending` के साथ। एक **waiter** आपके लिए `describe_instances` बार-बार check करता है जब तक state न आ जाए, और बहुत देर लगे तो error raise करता है:

```python
ec2.get_waiter("instance_running").wait(InstanceIds=[instance_id])
```

**Step 4 — हमेशा clean up करो।** पूरा life cycle `try`/`finally` (Lesson 12) के अंदर है, इसलिए बीच में कुछ fail **भी हो**, तो server terminate होता है:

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

(Practice mode में सब instant है; AWS पर कुल मिलाकर लगभग 1–2 minutes लगते हैं।)

| State | Compute charge? | Disk charge? | Data रहता है? |
|---|---|---|---|
| `running` | ✅ हाँ | ✅ हाँ | ✅ |
| `stopped` | ❌ नहीं | ✅ हाँ | ✅ |
| `terminated` | ❌ नहीं | ❌ नहीं | ❌ **हमेशा के लिए गया** |

---

## 6. सब कुछ clean up करो

▶️ Code: [`06_cleanup.py`](06_cleanup.py) · Run: `python lesson-18-boto3-s3-ec2\06_cleanup.py`

अच्छी cloud script अपने **undo** के साथ आती है। यह lab bucket (`state.json` से) और `CreatedBy=learner` tag वाला **हर** server जो अभी terminate नहीं हुआ, ढूँढती है, उन्हें दिखाती है, और delete करने से पहले पूछती है:

```
Region   : ap-south-1
Bucket   : learner-9b17f1b93094
Instances: (none)
Delete all of this? Type 'yes': yes
Deleted 12 object(s) and bucket learner-9b17f1b93094
```

S3 के दो rules जो यह handle करती है:

1. `delete_bucket` तभी चलता है जब bucket **empty** हो।
2. `delete_objects` एक call में **1,000 keys** तक delete करता है — exactly `list_objects_v2` का एक page, इसलिए हर page के लिए एक call।

Servers को **tag से** ढूँढना (कहीं saved ID से नहीं) का मतलब है कि crash हुई script के छोड़े servers भी पकड़ में आते हैं। सवाल skip करने के लिए `--yes` add करो (automation में useful)।

---

## 7. Real-world example: reports publish और share करना

▶️ Code: [`07_real_world_example.py`](07_real_world_example.py) · Run: `python lesson-18-boto3-s3-ec2\07_real_world_example.py`

Project #2 का log analyzer `report.md` और `summary.json` लिखता है। Real life में ऐसा job schedule पर चलता है और अपने results **publish** करता है। यह script वो pattern दिखाती है:

| Step | Code | क्यों |
|---|---|---|
| Dated keys | `reports/shop-platform/2026/12/13/152413/report.md` | organised; "पूरा December" एक prefix है |
| Content types | `text/markdown; charset=utf-8`, `application/json` | links सही खुलते हैं |
| Metadata | `Metadata={"project": project}` | बाद में files खोले बिना search/filter |
| Lifecycle rule | prefix `reports/` पर `Expiration: {"Days": 30}` | **S3 पुरानी reports खुद delete करता है** — storage कभी हमेशा के लिए नहीं बढ़ता |
| Share link | presigned URL, 1 hour | कुछ भी public किए बिना Slack/email पर भेजो |
| Retries | `Config(retries={"mode": "standard", ...})` | scheduled jobs को throttling झेलनी होती है |

```
Published under reports/shop-platform/2026/12/13/152413/
Lifecycle rule: delete-reports-after-30-days (Enabled)
Share link (1 hour): http://127.0.0.1:5000/learner-9b17f1b93094/reports/shop-platform/2026/...
  reports/shop-platform/2026/12/13/152413/summary.json  97 B
```

### 🌍 Real projects में यह कहाँ use होता है?

| Pattern | Real use |
|---|---|
| upload / download | datasets, ML models, backups, build artifacts |
| prefixes | `raw/`, `processed/`, `reports/YYYY/MM/DD/` data layouts |
| presigned GET | "अपना invoice download करो", reports share करना, browser में private image दिखाना |
| presigned PUT | users web/mobile app से files **सीधे** S3 पर upload करते हैं — आपका server bytes handle ही नहीं करता |
| lifecycle rules | पुराने logs को automatically delete करना या सस्ते storage में move करना |
| tag-based permissions | sandboxes जहाँ developers सिर्फ़ अपने resources छू सकते हैं |
| launch → wait → terminate | CI test environments, batch jobs, GPU jobs जिन्हें चलता नहीं छोड़ना चाहिए |
| GenAI | S3 में **RAG** के documents और **Bedrock batch jobs** के inputs/outputs रहते हैं (Phase 4) |

---

## ⚠️ Common mistakes

### 1. `us-east-1` / location वाली गड़बड़
```python
❌ s3 = boto3.client("s3", region_name="ap-south-1")
s3.create_bucket(Bucket="learner-abc")           # us-east-1 के बाहर LocationConstraint नहीं दिया
```
```
botocore.exceptions.ClientError: An error occurred (IllegalLocationConstraintException) when calling the CreateBucket operation: The unspecified location constraint is incompatible for the region specific endpoint this request was sent to.
```
और उल्टा — `LocationConstraint="us-east-1"` देना:
```
botocore.exceptions.ClientError: An error occurred (InvalidLocationConstraint) when calling the CreateBucket operation: The specified location-constraint is not valid
```
✅ `lab.create_bucket()` जैसा helper use करो।

### 2. Bucket name पहले से लिया हुआ या invalid
```
botocore.exceptions.ClientError: An error occurred (BucketAlreadyExists) when calling the CreateBucket operation: The requested bucket name is not available. ...
botocore.exceptions.ClientError: An error occurred (InvalidBucketName) when calling the CreateBucket operation: The specified bucket is not valid.
```
✅ Lowercase, कोई `_` नहीं, और एक random part: `learner-9b17f1b93094`। (`BucketAlreadyOwnedByYou` का मतलब है कि **आपने** इसे पहले ही बना लिया है।)

### 3. ऐसे folder में download करना जो exist नहीं करता
```python
❌ s3.download_file(bucket, "a.txt", "no_such_folder/a.txt")
```
```
FileNotFoundError: [Errno 2] No such file or directory: 'no_such_folder/a.txt.54ac5eAb'
```
✅ पहले `target.parent.mkdir(parents=True, exist_ok=True)`। (boto3 पहले एक temporary name पर download करके फिर rename करता है — इसीलिए वो अजीब suffix है।)

### 4. Arguments का order गड़बड़
```python
❌ s3.upload_file(bucket, "report.md", "local/report.md")      # पहले bucket? नहीं!
```
```
FileNotFoundError: [Errno 2] No such file or directory: 'learner-err'
```
✅ `upload_file(local_path, bucket, key)` और `download_file(bucket, key, local_path)` — upload में **local** path पहले है, download में आख़िर में। Confuse हो तो keyword arguments use करो: `upload_file(Filename=..., Bucket=..., Key=...)`।

### 5. ऐसी key जो exist नहीं करती
```
botocore.exceptions.ClientError: An error occurred (404) when calling the HeadObject operation: Not Found
botocore.exceptions.ClientError: An error occurred (NoSuchKey) when calling the GetObject operation: The specified key does not exist.
```
✅ Keys exact और case-sensitive होती हैं: `Reports/a.json` ≠ `reports/a.json`। `download_file` `404` report करता है (पहले `HeadObject` call करता है); `get_object` `NoSuchKey` report करता है।

### 6. ऐसा bucket delete करना जो empty नहीं है
```
botocore.exceptions.ClientError: An error occurred (BucketNotEmpty) when calling the DeleteBucket operation: The bucket you tried to delete is not empty
```
✅ पहले सारे objects delete करो (`06_cleanup.py` देखो)।

### 7. Policy allow नहीं करती
```
botocore.exceptions.ClientError: An error occurred (UnauthorizedOperation) when calling the RunInstances operation: You are not authorized to perform this operation. ...
```
✅ यह policy का काम करना है (जैसे आपने `t3.large` माँगा, या `CreatedBy` tag भूल गए)। कुछ launch किए बिना permissions test करने के लिए `DryRun=True` use करो (Exercise 5)।

### 8. Terminate करना भूल जाना 🔴 (error नहीं, हर hour bill!)
```python
❌ ec2.run_instances(...)        # ...और script खत्म हो गई, या crash हो गई
```
✅ `try`/`finally` + `terminate_instances`, हर चीज़ पर tags, एक clean-up script, और budget alert।

### 9. एक file share करने के लिए bucket public करना 🔴 (error नहीं, data leak!)
✅ Block Public Access on रखो। उसकी जगह short **presigned URL** से share करो।

### 10. Wait की जगह sleep करना 🔴 (error नहीं, flaky script!)
```python
❌ time.sleep(30)                 # शायद काफ़ी, शायद नहीं
```
✅ `ec2.get_waiter("instance_running").wait(InstanceIds=[...])` — exactly उतना wait करता है जितना ज़रूरी है और timeout पर clearly fail होता है।

---

## Quick recap

| Task | Code |
|---|---|
| Bucket बनाना | `s3.create_bucket(Bucket=n, CreateBucketConfiguration={"LocationConstraint": r})` (us-east-1 में नहीं) |
| File / data upload | `s3.upload_file(path, bucket, key)` / `s3.put_object(Bucket=, Key=, Body=, ContentType=)` |
| Download किए बिना info | `s3.head_object(Bucket=, Key=)` |
| Read / download | `s3.get_object(...)["Body"].read()` / `s3.download_file(bucket, key, path)` |
| List | `s3.get_paginator("list_objects_v2").paginate(Bucket=, Prefix=)` + `page.get("Contents", [])` |
| "Folders" | `Delimiter="/"` → `CommonPrefixes` |
| Share / upload करने देना | `s3.generate_presigned_url("get_object" / "put_object", Params=..., ExpiresIn=300)` |
| पुराना data auto-delete | `s3.put_bucket_lifecycle_configuration(...)` |
| Bucket delete | `delete_objects` (हर call में ≤ 1,000) → `delete_bucket` |
| Latest AMI | `ssm.get_parameter(Name="/aws/service/ami-amazon-linux-latest/...")` |
| Tags के साथ launch | `ec2.run_instances(..., TagSpecifications=[...])` |
| Wait | `ec2.get_waiter("instance_running" / "instance_stopped" / "instance_terminated").wait(...)` |
| Stop / start / terminate | `ec2.stop_instances` / `start_instances` / `terminate_instances(InstanceIds=[...])` |
| Permissions test | `DryRun=True` → `ClientError` code `DryRunOperation` = allowed |
| हमेशा clean up | `try` … `finally: terminate_instances(...)` + `06_cleanup.py` |

---

## 🏋️ Exercises

पहले `01_buckets.py` run करो। हर file `lesson-18-boto3-s3-ec2` folder के अंदर बनाओ (solutions lesson folder को `sys.path` में add करते हैं ताकि `import lab` कर सकें)। पहले खुद try करो, फिर solution देखो। खत्म होने पर `06_cleanup.py` run करो।

### Exercise 1 — पूरा folder upload करो 🟢 Easy
`ex1_upload_folder.py` बनाओ, जिसमें `upload_folder(s3, folder, bucket, prefix)` हो जो `sample_files/` के अंदर की हर file को `backup/sample_files/...` पर upload करे, sub-folders बनाए रखे और हर file का `ContentType` `mimetypes.guess_type()` से set करे (fallback `application/octet-stream`):
```
  backup/sample_files/notes/prompts.txt                text/plain
  backup/sample_files/notes/runbook.md                 text/markdown
  backup/sample_files/reports/2026-12-01-costs.json    application/json
  backup/sample_files/reports/2026-12-02-costs.json    application/json
Uploaded 4 files
```
✅ Solution: [`solutions/ex1_upload_folder.py`](solutions/ex1_upload_folder.py)

### Exercise 2 — Folder sizes 🟢 Easy
`ex2_folder_sizes.py` बनाओ। Paginator से हर **top-level "folder"** (key में पहले `/` से पहले वाला part) का object count और size जोड़ो, सबसे बड़ा पहले। Parts 1–4, Part 7 और Exercise 1 के बाद:
```
backup/          4 objects     465 B
reports/         5 objects     425 B
notes/           2 objects     267 B
uploads/         1 objects      27 B
TOTAL           12 objects    1.2 KB
```
✅ Solution: [`solutions/ex2_folder_sizes.py`](solutions/ex2_folder_sizes.py)

### Exercise 3 — Prefix download करो, जो है उसे skip करो 🟡 Medium
`ex3_download_prefix.py` बनाओ, जिसमें `download_prefix(s3, bucket, prefix, target)` हो जो `reports/` के अंदर का हर object `output/synced_reports/` में download करे, sub-folders बनाए रखे, और same size वाली local copy पहले से हो तो file **skip** करे। दो बार run करो:
```
Run 1: downloaded 5, skipped 0 (already up to date)
Run 2: downloaded 0, skipped 5 (already up to date)
```
💡 `aws s3 sync` के पीछे यही idea है।

✅ Solution: [`solutions/ex3_download_prefix.py`](solutions/ex3_download_prefix.py)

### Exercise 4 — Size check के साथ presigned upload 🟡 Medium
`ex4_presigned_upload.py` बनाओ। `uploads/small.txt` (14 bytes) और `uploads/big.txt` (5,000 bytes) के लिए presigned PUT links बनाओ, दोनों को `requests.put` से upload करो, फिर हर एक को `head_object` से check करो: 1,024 bytes तक की files रखो, बड़ी files **delete** करो:
```
PUT small.txt: HTTP 200 -> uploads/small.txt: 14 bytes - accepted
PUT big.txt: HTTP 200 -> uploads/big.txt: 5000 bytes - too big, deleted
```
💡 Presigned PUT size limit नहीं कर सकता — इसीलिए real apps upload के बाद check करते हैं (या presigned **POST** use करते हैं, जो कर सकता है)।

✅ Solution: [`solutions/ex4_presigned_upload.py`](solutions/ex4_presigned_upload.py)

### Exercise 5 — Dev servers stop करो, पहले dry run 🔴 Hard
पैसे बचाने के लिए कई teams हर शाम **dev** servers stop करती हैं। `ex5_stop_dev_servers.py` बनाओ:
- दो `t3.micro` servers launch करो, `Environment=dev` और `Environment=prod` tags के साथ (और `lab.LEARNER_TAGS`)।
- `running_with_env(env)` — `Filters` से उस `Environment` tag वाले **running** learner servers ढूँढो।
- `stop_servers(ids, dry_run)` — `stop_instances(..., DryRun=dry_run)` call करो। `DryRun=True` के साथ AWS कुछ stop नहीं करता; अगर आपको allowed **होता**, तो `DryRunOperation` code वाला `ClientError` देता है (और allowed न हो तो `UnauthorizedOperation`)।
- पहले dry run, फिर असली stop, और check करो कि सिर्फ़ `prod` running है।
- `finally` में **दोनों terminate** करो।
```
Launched test servers: ['i-291610cee7ca1010c', 'i-938f81848fe9ba63e']
1) dry run OK - would stop ['i-291610cee7ca1010c']
2) stopped ['i-291610cee7ca1010c']
3) still running: dev=[], prod=1 server(s)
Cleaned up: terminated ['i-291610cee7ca1010c', 'i-938f81848fe9ba63e']
```
Real AWS पर cost: दो `t3.micro` कुछ minutes के लिए — कुछ cents।

✅ Solution: [`solutions/ex5_stop_dev_servers.py`](solutions/ex5_stop_dev_servers.py)

---

🧹 **खत्म?** `python lesson-18-boto3-s3-ec2\06_cleanup.py` — फिर एक बार EC2 और S3 consoles खुद check करो। भरोसा करो, पर verify भी करो।

➡️ **Next:** [Lesson 19](../lesson-19-google-cloud-python/) — यही ideas **Google Cloud** पर: Google Cloud Python libraries के साथ Cloud Storage और Compute Engine।
