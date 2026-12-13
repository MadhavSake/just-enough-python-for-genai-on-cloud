# Lesson 17 — AWS Setup और boto3 Basics

🌐 [English](README.md) | **हिंदी**

🎯 **Interview prep:** इस lesson के [Interview questions & answers](interview-questions.hi.md)

Phase 3 यहाँ से शुरू होता है: आपका Python code एक real cloud से बात करता है। **boto3** Python के लिए AWS SDK है — AWS use करने वाली लगभग हर Python script, Lambda function और AI app के पीछे यही library है। Lessons 10–15 का सब कुछ यहाँ एक साथ आता है: आप **client objects** बनाएँगे (15), **methods** call करेंगे जो **web API** requests भेजते हैं (14), **nested dict** responses पढ़ेंगे (7, 11), और **exceptions** catch करेंगे (12)।

इस lesson के दो parts हैं:

- **Part A — AWS safely setup करना** (कोई code नहीं): ऐसा account जो bill से surprise न करे, **read-only** permissions वाला user, और `aws login` से signed-in AWS CLI।
- **Part B — boto3 basics** (7 scripts): clients, regions, responses, errors, pagination, और एक real account-inventory script।

> 🛡️ **इस lesson की हर script सिर्फ़ read करती है** (`describe…`, `list…`, `get…`)। ये calls free हैं और कुछ भी create, change या delete नहीं कर सकतीं। Part A में बनाया read-only user इसे सिर्फ़ promise नहीं, guarantee बना देता है।

> 💳 **अभी AWS account नहीं है, या card नहीं है?** नीचे दिया **Practice mode** use करो — एक fake AWS जो आपके computer पर चलता है। सारी scripts उसके साथ चलती हैं।

| # | Topic | File |
|---|---|---|
| 1 | Setup check करना | [`01_check_setup.py`](01_check_setup.py) |
| 2 | पहली AWS call: मैं कौन हूँ? | [`02_who_am_i.py`](02_who_am_i.py) |
| 3 | Clients, sessions और regions | [`03_clients_and_regions.py`](03_clients_and_regions.py) |
| 4 | Responses पढ़ना | [`04_reading_responses.py`](04_reading_responses.py) |
| 5 | Errors handle करना | [`05_handling_errors.py`](05_handling_errors.py) |
| 6 | Pagination | [`06_pagination.py`](06_pagination.py) |
| 7 | Real-world example: account inventory | [`07_real_world_example.py`](07_real_world_example.py) |

---

# Part A — AWS safely setup करना

AWS usage के हिसाब से bill करता है, इसलिए **setup में safety सबसे पहले है**। ये steps एक बार, इसी order में करो।

### Step 1 — Free plan पर account बनाओ

[aws.amazon.com](https://aws.amazon.com/free/) पर sign up करो। Verify करने के लिए AWS card माँगता है, free plan पर भी। Sign-up के समय **Free plan** चुनो:

| | Free plan | Paid plan |
|---|---|---|
| नए customers के credits | $100, और key services try करने पर $100 तक और | same |
| Charges | **कोई नहीं**, जब तक upgrade न करो | credits खत्म होने के बाद pay-as-you-go |
| कब खत्म | 6 months बाद, या credits खत्म होने पर | कभी नहीं |
| Services | ज़्यादातर common services (इस course के लिए काफ़ी) | सब |

Free Tier के rules बदलते रहते हैं, इसलिए sign up करते समय [AWS Free Tier page](https://aws.amazon.com/free/) पर current terms पढ़ लो।

### Step 2 — Root user को protect करो

जिस email + password से sign up किया, वो **root user** है: वो *कुछ भी* कर सकता है, account close करना भी। इसे master key की तरह treat करो।

1. Root से sign in → top-right account menu → **Security credentials** → **Assign MFA device** (phone पर authenticator app)।
2. Root user के लिए **कभी** access keys मत बनाओ।
3. Step 4 के बाद daily काम के लिए root use करना बंद करो।

### Step 3 — Budget alert set करो

Free plan पर भी यह habit बनाओ — paid account पर यह ज़रूरी है।

**Billing and Cost Management** → **Budgets** → **Create budget** → **Use a template** → **Zero spend budget** → अपना email → **Create**। कुछ भी $0.01 का भी cost करे, उसी moment AWS email कर देगा।

### Step 4 — Learning के लिए read-only IAM user बनाओ

**IAM** (Identity and Access Management) control करता है कि कौन क्या कर सकता है। अपने लिए एक user बनाओ जिसके पास सिर्फ़ वो permissions हों जो इस lesson को चाहिए:

1. **IAM** → **Users** → **Create user** → name `learner` → **Provide user access to the AWS Management Console** tick करो → password set करो।
2. **Attach policies directly**, और exactly ये दो AWS managed policies add करो:
   - `ReadOnlyAccess` — सब कुछ देख सकता है, कुछ change नहीं कर सकता
   - `SignInLocalDevelopmentAccess` — इस user को `aws login` use करने देता है (Step 6)
3. User create करो, उसका **console sign-in URL** copy करो, root से sign out करो, और `learner` से sign in करो। इस user के लिए भी MFA add करो।

यह **least privilege** है: किसी task को सिर्फ़ उतनी permissions दो जितनी चाहिए। Lesson 18 में resources create करने की permissions add करेंगे।

### Step 5 — AWS CLI install करो

AWS CLI एक command-line tool है। हमें यह मुख्य रूप से sign in के लिए चाहिए। PowerShell में:

```powershell
msiexec.exe /i https://awscli.amazonaws.com/AWSCLIV2.msi
```

PowerShell बंद करके फिर खोलो, फिर version check करो — `aws login` के लिए यह **2.32.0 या नया** होना चाहिए:

```powershell
aws --version
```

### Step 6 — `aws login` से sign in करो

```powershell
aws login
```

Browser खुलता है। अपना `learner` console session चुनो (या sign in करो)। पहली बार CLI region पूछता है — अपने सबसे पास वाला type करो, जैसे `ap-south-1` (Mumbai) या `us-east-1` (N. Virginia)। फिर check करो:

```powershell
aws sts get-caller-identity
```

आपका account number और `...:user/learner` दिखना चाहिए।

यह कैसे काम करता है: `aws login` आपके computer को **temporary credentials** देता है। CLI और boto3 इन्हें automatically refresh करते हैं, और session 12 hours तक चलता है; उसके बाद फिर `aws login` करो। दिन का काम खत्म हो, तो: `aws logout`।

> 🔑 **Access keys क्यों नहीं?** पुराना तरीका है *access key* (एक permanent ID + secret) बनाकर `aws configure` में paste करना। Permanent keys leak होती हैं — git commits, screenshots, chat messages में — और जब तक कोई delete न करे, valid रहती हैं। `aws login` आपके laptop पर कुछ भी permanent नहीं रखता। (AWS के **अंदर** चलने वाले programs, जैसे Lambda, को दोनों में से कुछ नहीं चाहिए: वो IAM **role** use करते हैं।)

### Step 7 — boto3 install करो

Repo folder से, virtual environment active करके:

```powershell
python -m pip install -r lesson-17-aws-boto3-basics\requirements.txt
python lesson-17-aws-boto3-basics\01_check_setup.py
```

`boto3[crt]` boto3 के साथ `awscrt` भी install करता है, जो `aws login` credentials use करने के लिए boto3 को चाहिए।

---

## 🧪 Practice mode — आपके computer पर fake AWS (optional)

[moto](https://github.com/getmoto/moto) एक library है जो AWS होने का नाटक करती है। Professionals इसे real account छुए बिना AWS code **test** करने के लिए use करते हैं। आप इससे बिना account के सीख सकते हो, या बिना किसी risk के experiment कर सकते हो।

**Terminal 1** — fake AWS start करो (इसे खुला रखो):

```powershell
moto_server -p 5000
```

**Terminal 2** — boto3 को उसकी तरफ़ point करो, sample data add करो, और lesson run करो:

```powershell
$env:AWS_ENDPOINT_URL = "http://127.0.0.1:5000"
$env:AWS_ACCESS_KEY_ID = "testing"
$env:AWS_SECRET_ACCESS_KEY = "testing"
$env:AWS_DEFAULT_REGION = "ap-south-1"
python lesson-17-aws-boto3-basics\practice_seed.py
python lesson-17-aws-boto3-basics\01_check_setup.py
```

`AWS_ENDPOINT_URL` boto3 को बताता है कि हर request AWS की जगह `127.0.0.1` पर भेजो। `testing` keys fake हैं — moto कुछ भी accept कर लेता है। [`practice_seed.py`](practice_seed.py) 2 buckets, 4 instances और 5 IAM roles बनाता है, और जब तक `AWS_ENDPOINT_URL` आपके computer की तरफ़ point न करे, **run होने से मना कर देता है** — इसलिए यह कभी real resources नहीं बना सकता।

ये variables सिर्फ़ तब तक रहते हैं जब तक वो terminal खुला है। नीचे के outputs practice mode के हैं (account `123456789012`, user `moto`); real AWS पर आपको अपने resources दिखेंगे।

---

# Part B — boto3 basics

## 1. Setup check करना

▶️ Code: [`01_check_setup.py`](01_check_setup.py) · Run: `python lesson-17-aws-boto3-basics\01_check_setup.py`

यह script AWS को **कोई call नहीं करती**। यह check करती है कि boto3 installed है और आपके credentials और region **ढूँढ** सकता है:

```python
session = boto3.Session()
credentials = session.get_credentials()    # ढूँढता है, पर कहीं भेजता नहीं
print(credentials.method)                  # कहाँ से आए: "login", "env", "shared-credentials-file"...
```

```
boto3    : 1.44.23
awscrt   : 0.38.0  (needed for 'aws login' credentials)
Profile  : default
Region   : ap-south-1
Creds    : found (source: login)
```

**boto3 credentials कैसे ढूँढता है?** यह एक fixed order में देखता है और जो पहले मिले वही use करता है। सबसे important जगहें:

| Order | कहाँ | Typical use |
|---|---|---|
| 1 | code में parameters: `boto3.client(..., aws_access_key_id=...)` | ❌ लगभग कभी नहीं — code में secrets |
| 2 | environment variables `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY` | CI pipelines, practice mode |
| 3 | `aws configure sso` / `aws login` / `~/.aws/credentials` files | ✅ आपका laptop |
| 4 | machine का IAM **role** (EC2, Lambda, ECS…) | ✅ AWS के अंदर चलने वाला code — कोई keys ही नहीं |

इसी order की वजह से **same script** आपके laptop पर और Lambda में बिना changes के चलती है: वो credentials का कभी ज़िक्र ही नहीं करती।

---

## 2. पहली AWS call: मैं कौन हूँ?

▶️ Code: [`02_who_am_i.py`](02_who_am_i.py) · Run: `python lesson-17-aws-boto3-basics\02_who_am_i.py`

```python
import boto3

sts = boto3.client("sts")                  # एक AWS service के लिए client
response = sts.get_caller_identity()       # एक method = एक AWS API call
```

`sts.get_caller_identity()` AWS का "hello world" है: free है, कोई permission नहीं चाहिए, और बताता है कि आपका code **कौन सी identity** use कर रहा है। कुछ "काम नहीं कर रहा" हो, तो सबसे पहले यही run करो।

```
<class 'dict'>
Account : 123456789012
User ARN: arn:aws:sts::123456789012:user/moto
User ID : AKIAIOSFODNN7EXAMPLE
HTTP 200, request id pirc2OUciRu3XRyTloV8i76YakhQ24QgZIhu6cUChcofLtly75dc
Service = sts, resource = user/moto
```

हर response एक **dict** है, और हर dict में `ResponseMetadata` होता है, जिसमें HTTP status और एक **request ID** होती है (problem report करने पर AWS support यही माँगता है)।

**ARN** (Amazon Resource Name) किसी भी चीज़ का AWS वाला पूरा, unique name है:

```
arn:aws:iam::123456789012:user/learner
arn : partition : service : region : account : resource
```

(IAM global है, इसलिए region वाला part खाली है।)

---

## 3. Clients, sessions और regions

▶️ Code: [`03_clients_and_regions.py`](03_clients_and_regions.py) · Run: `python lesson-17-aws-boto3-basics\03_clients_and_regions.py`

| चीज़ | क्या है | Example |
|---|---|---|
| **client** | **एक region** में **एक service** का object; हर API operation के लिए एक method | `boto3.client("ec2")` |
| **session** | settings रखता है: credentials, profile, default region; clients बनाता है | `boto3.Session(region_name="ap-south-1")` |
| **region** | एक अलग AWS location, जिसके अपने resources हैं | `ap-south-1`, `us-east-1` |

```python
ec2 = boto3.client("ec2")                                   # config से default region
ec2_virginia = boto3.client("ec2", region_name="us-east-1") # एक specific region
ec2.meta.region_name                                        # 'ap-south-1'
```

```
Default region: ap-south-1
Second client : us-east-1
39 regions enabled, e.g. ['af-south-1', 'ap-east-1', 'ap-east-2', 'ap-northeast-1']
Session client: ap-south-1
Can this client do describe_instances? True
How many operations does the EC2 client have? 867
```

(Real नए account पर कम regions दिखेंगे — कुछ को पहले turn on करना पड़ता है।)

⚠️ **Regions अलग-अलग हैं।** `us-east-1` का server `ap-south-1` वाले client को दिखता ही नहीं। कुछ services **global** हैं — जैसे IAM — और S3 bucket **names** global हैं, भले हर bucket एक region में रहता है।

💡 पुराने code में `boto3.resource("s3")` दिख सकता है — एक higher-level, object-style interface। AWS ने इसमें features add करना बंद कर दिया है, इसलिए **clients** use करो। हर AWS service का client होता है।

💡 **Method names कहाँ से आते हैं?** हर AWS API operation `snake_case` में method बन जाता है: `DescribeInstances` → `describe_instances()`, `ListBuckets` → `list_buckets()`। [boto3 documentation](https://docs.aws.amazon.com/boto3/latest/) में हर method उसके parameters और response shape के साथ listed है — आप इसे लगातार use करोगे।

---

## 4. Responses पढ़ना

▶️ Code: [`04_reading_responses.py`](04_reading_responses.py) · Run: `python lesson-17-aws-boto3-basics\04_reading_responses.py`

Responses **nested dicts और lists** हैं — बिल्कुल Lesson 11 के JSON जैसे। S3 simple है:

```python
buckets = s3.list_buckets()["Buckets"]          # dicts की list
for bucket in buckets:
    print(bucket["Name"], bucket["CreationDate"])
```

EC2 ज़्यादा deep है: `Reservations` → `Instances` → `Tags`:

```python
response = ec2.describe_instances()
instances = [inst for res in response["Reservations"] for inst in res["Instances"]]
```

यह एक line **nested list comprehension** है: हर reservation के लिए, उसके हर instance के लिए, instance रखो। यह दो nested `for` loops जैसा ही है।

AWS **tags** `{"Key": ..., "Value": ...}` dicts की list के रूप में आते हैं, जिसमें search करना awkward है। इन्हें normal dict में बदलो:

```python
def tags_to_dict(tags):
    return {tag["Key"]: tag["Value"] for tag in tags or []}

name = tags_to_dict(inst.get("Tags")).get("Name", "(no name)")
```

`inst["Tags"]` नहीं, `inst.get("Tags")` — क्योंकि बिना tags वाले instance में `Tags` key होती ही **नहीं**। `tags or []` उस `None` को handle करता है।

```
2 bucket(s)
  learner-reports-demo           created 2026-12-13
  learner-logs-demo              created 2026-12-13
3 instance(s) in ap-south-1
  i-3252cc64a0c61e143  t3.micro   running  web-1
  i-66d18981e461b090b  t3.micro   running  web-2
  i-16319867df3e8ee9b  t3.large   stopped  batch
```

💡 `CreationDate` और `LaunchTime` जैसी dates असली Python `datetime` objects हैं (UTC में), इसलिए `f"{created:%Y-%m-%d}"` काम करता है। Response को JSON में save करने के लिए `json.dumps(response, default=str)` use करो — JSON में date type नहीं होता।

---

## 5. Errors handle करना

▶️ Code: [`05_handling_errors.py`](05_handling_errors.py) · Run: `python lesson-17-aws-boto3-basics\05_handling_errors.py`

लगभग हर AWS error एक **`ClientError`** है: request AWS तक पहुँची और AWS ने मना कर दिया। Important part **error code** है:

```python
from botocore.exceptions import ClientError

try:
    ec2.describe_instances(InstanceIds=["i-0000000000000dead"])
except ClientError as error:
    code = error.response["Error"]["Code"]          # 'InvalidInstanceID.NotFound'
    message = error.response["Error"]["Message"]
```

```
Code   : InvalidInstanceID.NotFound
Message: The instance ID 'i-0000000000000dead' does not exist
HTTP   : 400
```

✅ **Codes compare करो, message text कभी नहीं** — messages बदल सकते हैं; codes API का हिस्सा हैं। जिन codes की उम्मीद है उन्हें handle करो, और बाकी को **re-raise** करो ताकि असली problems छुपें नहीं:

```python
except ClientError as error:
    code = error.response["Error"]["Code"]
    if code in ("404", "NoSuchBucket"):
        return "does not exist"
    if code in ("403", "AccessDenied"):
        return "exists but belongs to someone else (or you lack permission)"
    raise
```

जिन error families से आपका सामना होगा:

| Exception | मतलब | कब |
|---|---|---|
| `ClientError` | AWS ने request मना की | गलत ID, permission नहीं, login expired, throttling |
| `ParamValidationError` | boto3 ने **भेजने से पहले** मना किया | गलत parameter name या type |
| `NoCredentialsError` | credentials नहीं मिले | sign in नहीं किया |
| `NoRegionError` | region set नहीं | config में default region नहीं |

```
ParamValidationError: Parameter validation failed:
Invalid type for parameter InstanceIds, value: i-0000000000000dead, type: <class 'str'>, valid types: <class 'list'>, <class 'tuple'>
```

💡 Throttling (`ThrottlingException`, `RequestLimitExceeded`) भी एक `ClientError` है — पर boto3 इसे **आपके लिए पहले ही retry** करता है (Section 7)।

---

## 6. Pagination

▶️ Code: [`06_pagination.py`](06_pagination.py) · Run: `python lesson-17-aws-boto3-basics\06_pagination.py`

कई AWS APIs results **एक बार में एक page** return करती हैं (जैसे S3 के लिए एक call में 1,000 objects तक, या IAM के लिए 100 roles)। **एक call = एक page।** यह भूल गए, तो आपकी script चुपचाप data के सिर्फ़ एक हिस्से पर काम करती है।

Manual तरीका — "marker" के साथ तब तक call करते रहो जब तक और pages न बचें:

```python
roles, kwargs = [], {"MaxItems": 2}
while True:
    page = iam.list_roles(**kwargs)
    roles += page["Roles"]
    if not page["IsTruncated"]:
        break
    kwargs["Marker"] = page["Marker"]
```

आसान तरीका — एक **paginator** यह loop आपके लिए चलाता है:

```python
paginator = iam.get_paginator("list_roles")
for page in paginator.paginate():
    for role in page["Roles"]:
        print(role["RoleName"])
```

```
One call    : 2 roles, more pages? True
Manual loop : 5 roles
Paginator   : 5 roles in 3 pages
```

हर service अपने "next page" field का name अलग रखती है (`Marker`, `NextToken`, `ContinuationToken`…) — paginators यह छुपा देते हैं। ✅ **Rule:** जब कोई method चीज़ों की list return करे, `client.can_paginate("method_name")` check करो, और `True` हो तो paginator use करो।

---

## 7. Real-world example: account inventory

▶️ Code: [`07_real_world_example.py`](07_real_world_example.py) · Run: `python lesson-17-aws-boto3-basics\07_real_world_example.py`

एक classic पहली AWS script: **"मेरे account में, हर region में, क्या चल रहा है?"** सबसे common surprise bill वो server होता है जो किसी ने दूसरे region में start करके भुला दिया।

```python
from botocore.config import Config

AWS_CONFIG = Config(connect_timeout=5, read_timeout=15,
                    retries={"mode": "standard", "max_attempts": 5})
ec2 = boto3.client("ec2", region_name=region, config=AWS_CONFIG)
```

`Config` **timeouts** (Lesson 14) और throttling व temporary errors के लिए backoff के साथ boto3 के built-in **retries** (Lesson 12) set करता है — retry loop खुद नहीं लिखना पड़ता।

Script paginator के साथ हर enabled region पर loop करती है, instances को plain dicts में collect करती है, S3 buckets list करती है, running instances print करती है (उनके पैसे लगते हैं), और `output/inventory.json` save करती है:

```
Account ...9012: scanning 39 regions
EC2 instances: 4 {'running': 3, 'stopped': 1}
  RUNNING (costs money): ap-south-1 i-3252cc64a0c61e143 t3.micro web-1
  RUNNING (costs money): ap-south-1 i-66d18981e461b090b t3.micro web-2
  RUNNING (costs money): us-east-1 i-5a3ba819ca850d398 m5.large forgotten-test
S3 buckets   : 2
Saved        : output/inventory.json
```

`us-east-1` में `forgotten-test` देखो — सिर्फ़ default region check करने वाली script इसे कभी नहीं ढूँढती। Report account ID के सिर्फ़ last 4 digits रखती है: account IDs secret नहीं हैं, पर उन्हें फैलाने की ज़रूरत भी नहीं।

### 🌍 Real projects में यह कहाँ use होता है?

| ऐसी script | किस काम के लिए |
|---|---|
| regions में inventory | cost reviews, audits, भूले हुए resources ढूँढना |
| start-up पर `get_caller_identity()` | log करना कि job *किस* role से चला; गलत account हो तो तुरंत fail |
| tags पढ़ना (`tags_to_dict`) | हर team/project की cost reports, "यह किसका है?" |
| paginators | कुछ से ज़्यादा resources वाला कोई भी account |
| `Config(retries=...)` | AWS को बार-बार call करने वाले Lambda functions और CI jobs |
| moto (practice mode) | CI में AWS code के **unit tests** — कोई account नहीं, कोई cost नहीं |

और GenAI के लिए: Phase 4 में आप `boto3.client("bedrock-runtime")` बनाकर `.converse(...)` call करोगे — client, region, credentials, error और retry rules सब यहीं जैसे।

---

## ⚠️ Common mistakes

### 1. Sign in नहीं किया
```
botocore.exceptions.NoCredentialsError: Unable to locate credentials
```
✅ `aws login` run करो, फिर check के लिए `aws sts get-caller-identity`।

### 2. Region set नहीं
```python
❌ boto3.client("ec2")       # कोई default region configured नहीं
```
```
botocore.exceptions.NoRegionError: You must specify a region.
```
✅ `aws configure set region ap-south-1`, या `boto3.client("ec2", region_name="ap-south-1")`।

### 3. CRT extra के बिना boto3, और `aws login` use करना
```
botocore.exceptions.MissingDependencyException: Missing Dependency: Using the login credential provider requires an additional dependency. You will need to pip install "botocore[crt]" before proceeding.
```
✅ `python -m pip install "boto3[crt]"` (यह इस lesson के `requirements.txt` में है)।

### 4. Login expire हो गया
```
botocore.exceptions.ClientError: An error occurred (ExpiredToken) when calling the GetCallerIdentity operation: The security token included in the request is expired
```
✅ फिर से `aws login`। Sessions 12 hours तक चलते हैं।

### 5. Method name में typo
```python
❌ s3.list_bucket()
```
```
AttributeError: 'S3' object has no attribute 'list_bucket'. Did you mean: 'list_buckets'?
```
✅ Method names `snake_case` में API names हैं — boto3 docs check करो।

### 6. गलत parameter type
```python
❌ ec2.describe_instances(InstanceIds="i-0123456789abcdef0")     # list नहीं, string
```
```
ParamValidationError: Parameter validation failed:
Invalid type for parameter InstanceIds, value: i-0123456789abcdef0, type: <class 'str'>, valid types: <class 'list'>, <class 'tuple'>
```
✅ `InstanceIds=["i-0123456789abcdef0"]` — "Ids" मतलब list।

### 7. गलत region में देखना 🔴 (error नहीं, empty result!)
```python
❌ boto3.client("ec2", region_name="eu-west-1").describe_instances()
# {'Reservations': [], ...}   <- आपके servers ap-south-1 में हैं
```
✅ Results empty लगें तो `client.meta.region_name` print करो, या सारे regions scan करो (Section 7)।

### 8. Pagination भूल जाना 🔴 (error नहीं, data missing!)
```python
❌ roles = iam.list_roles()["Roles"]      # सिर्फ़ पहला page
```
✅ `iam.get_paginator("list_roles").paginate()`।

### 9. Code में access keys 🔴 (error नहीं, keys leak!)
```python
❌ boto3.client("s3", aws_access_key_id="AKIA...", aws_secret_access_key="...")
```
✅ Code में credentials कभी मत रखो। Laptop पर `aws login` और AWS के अंदर IAM roles use करो — तब आपके code को credentials की ज़रूरत ही नहीं।

---

## Quick recap

| Concept | Example |
|---|---|
| Install | `python -m pip install "boto3[crt]"` |
| Sign in (laptop) | `aws login` → `aws sts get-caller-identity` |
| Client | `boto3.client("ec2", region_name="ap-south-1")` |
| Session | `boto3.Session(profile_name=..., region_name=...)` |
| मैं कौन हूँ | `boto3.client("sts").get_caller_identity()` |
| Client का region | `client.meta.region_name` |
| Nested response | `[i for r in resp["Reservations"] for i in r["Instances"]]` |
| Optional keys | `inst.get("Tags")`, `tags or []` |
| AWS error | `except ClientError as e: e.response["Error"]["Code"]` |
| सारे pages | `client.get_paginator("list_roles").paginate()` |
| Timeouts + retries | `Config(connect_timeout=5, read_timeout=15, retries={"mode": "standard", "max_attempts": 5})` |
| Practice / tests | `moto_server` + `AWS_ENDPOINT_URL` |

---

## 🏋️ Exercises

हर file `lesson-17-aws-boto3-basics` folder के अंदर बनाओ और run करो — real AWS (read-only) पर या practice mode में। पहले खुद try करो, फिर solution देखो। नीचे के outputs practice mode के हैं।

### Exercise 1 — Friendly "who am I" 🟢 Easy
`ex1_who_am_i.py` बनाओ। Account के सिर्फ़ last 4 digits दिखाकर print करो, region भी, और ARN से बनी identity की plain description:
- `...:root` → `ROOT user - please use an IAM user for daily work!`
- `...:user/learner` → `IAM user learner`
- `...:assumed-role/ci-deploy-role/github-run-42` → `role ci-deploy-role (session github-run-42)`
```
Account : ********9012
You are : IAM user moto
Region  : ap-south-1
Test    : ROOT user - please use an IAM user for daily work!
Test    : role ci-deploy-role (session github-run-42)
```
✅ Solution: [`solutions/ex1_who_am_i.py`](solutions/ex1_who_am_i.py)

### Exercise 2 — Age के हिसाब से buckets 🟢 Easy
`ex2_bucket_ages.py` बनाओ। अपने buckets **सबसे पुराने पहले** list करो, हर एक की age days में। कोई न हो तो `No buckets yet.` print करो।

💡 `datetime.now(timezone.utc) - bucket["CreationDate"]` एक `timedelta` देता है; `.days` use करो।
```
learner-reports-demo           2026-12-13     0 days old
learner-logs-demo              2026-12-13     0 days old
Total: 2
```
✅ Solution: [`solutions/ex2_bucket_ages.py`](solutions/ex2_bucket_ages.py)

### Exercise 3 — Instance table 🟡 Medium
`ex3_instance_table.py` बनाओ। **Paginator** से एक region के instances list करो (default, या `sys.argv` से command-line argument के रूप में दिया region), name के हिसाब से sorted, और state के हिसाब से count करो:
```
Region: ap-south-1
NAME            ID                    TYPE       STATE     LAUNCHED
batch           i-16319867df3e8ee9b   t3.large   stopped   2026-12-13
web-1           i-3252cc64a0c61e143   t3.micro   running   2026-12-13
web-2           i-66d18981e461b090b   t3.micro   running   2026-12-13
3 instance(s): 2 running, 1 stopped
```
✅ Solution: [`solutions/ex3_instance_table.py`](solutions/ex3_instance_table.py)

### Exercise 4 — Friendly error messages 🟡 Medium
`ex4_friendly_errors.py` बनाओ, जिसमें `safe_call(method, **kwargs)` हो जो `(result, None)` या `(None, "Code: helpful hint")` return करे। `AccessDenied`, `UnauthorizedOperation`, `ExpiredToken`, `InvalidInstanceID.NotFound`, `404` जैसे codes के लिए hints का dict use करो; बाकी codes के लिए AWS का message। `NoCredentialsError` और `NoRegionError` भी catch करो।
```
existing call     -> OK
unknown instance  -> InvalidInstanceID.NotFound: no instance with that ID in this region - check the ID and region
bad instance id   -> InvalidInstanceID.NotFound: no instance with that ID in this region - check the ID and region
missing bucket    -> 404: not found
```
(Real AWS पर `"server-1"` से `InvalidInstanceID.Malformed` आता है — moto असली AWS से simple है।)

💡 Method को call किए बिना pass करो: `safe_call(ec2.describe_regions)` — functions भी objects हैं।

✅ Solution: [`solutions/ex4_friendly_errors.py`](solutions/ex4_friendly_errors.py)

### Exercise 5 — सारे regions में running-cost check 🔴 Hard
`ex5_running_cost_check.py` बनाओ। हर enabled region में सिर्फ़ **running** instances ढूँढो — filtering AWS को करने दो: `Filters=[{"Name": "instance-state-name", "Values": ["running"]}]`। एक छोटे price dict से हर एक की monthly cost estimate करो (`{"t3.micro": 0.0104, "m5.large": 0.096, ...}` USD/hour × 730), जिन types का price नहीं है उन्हें list करो, timeouts और retries वाला `Config` use करो, और `output/running_cost.json` save करो।
```
ap-south-1   i-3252cc64a0c61e143   t3.micro  web-1           ~$   7.59/month
ap-south-1   i-66d18981e461b090b   t3.micro  web-2           ~$   7.59/month
us-east-1    i-5a3ba819ca850d398   m5.large  forgotten-test  ~$  70.08/month
3 running instance(s) in 39 regions, about $85.26/month
Saved: output/running_cost.json
```
💡 Prices region के हिसाब से अलग होते हैं और समय के साथ बदलते हैं — real tools AWS Pricing API या Cost Explorer use करते हैं। Surprises पकड़ने के लिए rough table काफ़ी है।

✅ Solution: [`solutions/ex5_running_cost_check.py`](solutions/ex5_running_cost_check.py)

---

➡️ **Next:** [Lesson 18](../lesson-18-boto3-s3-ec2/) — **S3 और EC2** के साथ boto3 hands-on: files upload और download, presigned URLs, servers start और stop — clean-up steps के साथ, ताकि कुछ भी पैसे खाता न रहे।
