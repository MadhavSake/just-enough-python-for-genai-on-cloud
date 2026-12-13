# Lesson 17 — AWS Setup and boto3 Basics

🌐 **English** | [हिंदी](README.hi.md)

🎯 **Interview prep:** [Interview questions & answers](interview-questions.md) for this lesson

Phase 3 starts here: your Python code talks to a real cloud. **boto3** is the AWS SDK for Python — the library behind almost every Python script, Lambda function and AI app that uses AWS. Everything from Lessons 10–15 comes together here: you'll create **client objects** (15), call **methods** that send **web API** requests (14), read **nested dict** responses (7, 11), and catch **exceptions** (12).

This lesson has two parts:

- **Part A — Set up AWS safely** (no code): an account that can't surprise you with a bill, a user with **read-only** permissions, and the AWS CLI signed in with `aws login`.
- **Part B — boto3 basics** (7 scripts): clients, regions, responses, errors, pagination, and a real account-inventory script.

> 🛡️ **Every script in this lesson only reads** (`describe…`, `list…`, `get…`). These calls are free and can't create, change or delete anything. The read-only user you create in Part A makes that a guarantee, not just a promise.

> 💳 **No AWS account yet, or no card?** Use **Practice mode** below — a fake AWS that runs on your computer. All the scripts work with it.

| # | Topic | File |
|---|---|---|
| 1 | Check your setup | [`01_check_setup.py`](01_check_setup.py) |
| 2 | Your first AWS call: who am I? | [`02_who_am_i.py`](02_who_am_i.py) |
| 3 | Clients, sessions and regions | [`03_clients_and_regions.py`](03_clients_and_regions.py) |
| 4 | Reading responses | [`04_reading_responses.py`](04_reading_responses.py) |
| 5 | Handling errors | [`05_handling_errors.py`](05_handling_errors.py) |
| 6 | Pagination | [`06_pagination.py`](06_pagination.py) |
| 7 | Real-world example: account inventory | [`07_real_world_example.py`](07_real_world_example.py) |

---

# Part A — Set up AWS safely

AWS bills by usage, so **the setup is about safety first**. Do these steps once, in order.

### Step 1 — Create an account on the Free plan

Sign up at [aws.amazon.com](https://aws.amazon.com/free/). AWS asks for a card to verify you, even on the free plan. At sign-up, choose the **Free plan**:

| | Free plan | Paid plan |
|---|---|---|
| Credits for new customers | $100, plus up to $100 more for trying key services | same |
| Charges | **none**, unless you upgrade | pay-as-you-go once credits run out |
| Ends | after 6 months, or when credits run out | never |
| Services | most common ones (enough for this course) | all |

Free Tier rules change, so read the current terms on the [AWS Free Tier page](https://aws.amazon.com/free/) when you sign up.

### Step 2 — Protect the root user

The email + password you signed up with is the **root user**: it can do *anything*, including closing the account. Treat it like a master key.

1. Sign in as root → top-right account menu → **Security credentials** → **Assign MFA device** (an authenticator app on your phone).
2. **Never** create access keys for the root user.
3. After Step 4, stop using root for daily work.

### Step 3 — Set a budget alert

Even on the Free plan, build the habit — on a paid account it's essential.

**Billing and Cost Management** → **Budgets** → **Create budget** → **Use a template** → **Zero spend budget** → your email → **Create**. AWS will email you the moment anything costs even $0.01.

### Step 4 — Create a read-only IAM user for learning

**IAM** (Identity and Access Management) controls who can do what. Create a user for yourself with only the permissions this lesson needs:

1. **IAM** → **Users** → **Create user** → name `learner` → tick **Provide user access to the AWS Management Console** → set a password.
2. **Attach policies directly**, and add exactly these two AWS managed policies:
   - `ReadOnlyAccess` — can look at everything, change nothing
   - `SignInLocalDevelopmentAccess` — lets this user use `aws login` (Step 6)
3. Create the user, copy its **console sign-in URL**, sign out of root, and sign in as `learner`. Add MFA for this user too.

This is **least privilege**: give only the permissions a task needs. In Lesson 18 you'll add permissions to create resources.

### Step 5 — Install the AWS CLI

The AWS CLI is a command-line tool. We need it mainly for signing in. In PowerShell:

```powershell
msiexec.exe /i https://awscli.amazonaws.com/AWSCLIV2.msi
```

Close and reopen PowerShell, then check the version — it must be **2.32.0 or newer** for `aws login`:

```powershell
aws --version
```

### Step 6 — Sign in with `aws login`

```powershell
aws login
```

A browser opens. Choose your `learner` console session (or sign in). The first time, the CLI asks for a region — type the one nearest you, for example `ap-south-1` (Mumbai) or `us-east-1` (N. Virginia). Then check:

```powershell
aws sts get-caller-identity
```

You should see your account number and `...:user/learner`.

How it works: `aws login` gives your computer **temporary credentials**. The CLI and boto3 refresh them automatically, and the session lasts up to 12 hours; after that, run `aws login` again. When you're done for the day: `aws logout`.

> 🔑 **Why not access keys?** The older way is to create an *access key* (a permanent ID + secret) and paste it into `aws configure`. Permanent keys get leaked — in git commits, screenshots, chat messages — and stay valid until someone deletes them. `aws login` keeps nothing permanent on your laptop. (Programs running **inside** AWS, like Lambda, don't need either: they use an IAM **role**.)

### Step 7 — Install boto3

From the repo folder, with your virtual environment active:

```powershell
python -m pip install -r lesson-17-aws-boto3-basics\requirements.txt
python lesson-17-aws-boto3-basics\01_check_setup.py
```

`boto3[crt]` installs boto3 plus `awscrt`, which boto3 needs to use `aws login` credentials.

---

## 🧪 Practice mode — a fake AWS on your computer (optional)

[moto](https://github.com/getmoto/moto) is a library that pretends to be AWS. It's used by professionals to **test** AWS code without touching a real account. You can use it to learn without an account, or to experiment without any risk.

**Terminal 1** — start the fake AWS (keep it open):

```powershell
moto_server -p 5000
```

**Terminal 2** — point boto3 at it, add sample data, and run the lesson:

```powershell
$env:AWS_ENDPOINT_URL = "http://127.0.0.1:5000"
$env:AWS_ACCESS_KEY_ID = "testing"
$env:AWS_SECRET_ACCESS_KEY = "testing"
$env:AWS_DEFAULT_REGION = "ap-south-1"
python lesson-17-aws-boto3-basics\practice_seed.py
python lesson-17-aws-boto3-basics\01_check_setup.py
```

`AWS_ENDPOINT_URL` tells boto3 to send every request to `127.0.0.1` instead of AWS. The `testing` keys are fake — moto accepts anything. [`practice_seed.py`](practice_seed.py) creates 2 buckets, 4 instances and 5 IAM roles, and **refuses to run** unless `AWS_ENDPOINT_URL` points at your computer, so it can never create real resources.

These variables only last until you close that terminal. The outputs below come from practice mode (account `123456789012`, user `moto`); on real AWS you'll see your own resources.

---

# Part B — boto3 basics

## 1. Check your setup

▶️ Code: [`01_check_setup.py`](01_check_setup.py) · Run: `python lesson-17-aws-boto3-basics\01_check_setup.py`

This script makes **no calls to AWS**. It checks that boto3 is installed and that it can **find** your credentials and region:

```python
session = boto3.Session()
credentials = session.get_credentials()    # finds them, but doesn't send them anywhere
print(credentials.method)                  # WHERE they came from: "login", "env", "shared-credentials-file"...
```

```
boto3    : 1.44.23
awscrt   : 0.38.0  (needed for 'aws login' credentials)
Profile  : default
Region   : ap-south-1
Creds    : found (source: login)
```

**How does boto3 find credentials?** It looks in a fixed order and uses the first one it finds. The most important places:

| Order | Where | Typical use |
|---|---|---|
| 1 | parameters in your code: `boto3.client(..., aws_access_key_id=...)` | ❌ almost never — secrets in code |
| 2 | environment variables `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY` | CI pipelines, practice mode |
| 3 | `aws configure sso` / `aws login` / `~/.aws/credentials` files | ✅ your laptop |
| 4 | the IAM **role** of the machine (EC2, Lambda, ECS…) | ✅ code running inside AWS — no keys at all |

That order is why the **same script** works on your laptop and in Lambda without changes: it never mentions credentials.

---

## 2. Your first AWS call: who am I?

▶️ Code: [`02_who_am_i.py`](02_who_am_i.py) · Run: `python lesson-17-aws-boto3-basics\02_who_am_i.py`

```python
import boto3

sts = boto3.client("sts")                  # a client for one AWS service
response = sts.get_caller_identity()       # one method = one AWS API call
```

`sts.get_caller_identity()` is the "hello world" of AWS: free, needs no permissions, and tells you **which identity** your code is using. It's the first thing to run when something "doesn't work".

```
<class 'dict'>
Account : 123456789012
User ARN: arn:aws:sts::123456789012:user/moto
User ID : AKIAIOSFODNN7EXAMPLE
HTTP 200, request id pirc2OUciRu3XRyTloV8i76YakhQ24QgZIhu6cUChcofLtly75dc
Service = sts, resource = user/moto
```

Every response is a **dict**, and every dict has `ResponseMetadata` with the HTTP status and a **request ID** (AWS support asks for it when you report a problem).

An **ARN** (Amazon Resource Name) is AWS's full, unique name for anything:

```
arn:aws:iam::123456789012:user/learner
arn : partition : service : region : account : resource
```

(IAM is global, so the region part is empty.)

---

## 3. Clients, sessions and regions

▶️ Code: [`03_clients_and_regions.py`](03_clients_and_regions.py) · Run: `python lesson-17-aws-boto3-basics\03_clients_and_regions.py`

| Thing | What it is | Example |
|---|---|---|
| **client** | an object for **one service** in **one region**; one method per API operation | `boto3.client("ec2")` |
| **session** | holds settings: credentials, profile, default region; creates clients | `boto3.Session(region_name="ap-south-1")` |
| **region** | a separate AWS location with its own resources | `ap-south-1`, `us-east-1` |

```python
ec2 = boto3.client("ec2")                                   # default region from your config
ec2_virginia = boto3.client("ec2", region_name="us-east-1") # a specific region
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

(On a real new account you'll see fewer regions — some must be turned on first.)

⚠️ **Regions are separate.** A server in `us-east-1` is invisible to a client for `ap-south-1`. A few services are **global** — IAM, for example — and S3 bucket **names** are global even though each bucket lives in one region.

💡 You may see old code using `boto3.resource("s3")` — a higher-level, object-style interface. AWS has stopped adding features to it, so use **clients**. Every AWS service has a client.

💡 **Where do the method names come from?** Each AWS API operation becomes a method in `snake_case`: `DescribeInstances` → `describe_instances()`, `ListBuckets` → `list_buckets()`. The [boto3 documentation](https://docs.aws.amazon.com/boto3/latest/) lists every method with its parameters and response shape — you'll use it constantly.

---

## 4. Reading responses

▶️ Code: [`04_reading_responses.py`](04_reading_responses.py) · Run: `python lesson-17-aws-boto3-basics\04_reading_responses.py`

Responses are **nested dicts and lists** — exactly like the JSON in Lesson 11. S3 is simple:

```python
buckets = s3.list_buckets()["Buckets"]          # a list of dicts
for bucket in buckets:
    print(bucket["Name"], bucket["CreationDate"])
```

EC2 is deeper: `Reservations` → `Instances` → `Tags`:

```python
response = ec2.describe_instances()
instances = [inst for res in response["Reservations"] for inst in res["Instances"]]
```

That one line is a **nested list comprehension**: for each reservation, for each instance in it, keep the instance. It's the same as two nested `for` loops.

AWS **tags** come as a list of `{"Key": ..., "Value": ...}` dicts, which is awkward to search. Turn them into a normal dict:

```python
def tags_to_dict(tags):
    return {tag["Key"]: tag["Value"] for tag in tags or []}

name = tags_to_dict(inst.get("Tags")).get("Name", "(no name)")
```

`inst.get("Tags")` — not `inst["Tags"]` — because an instance with no tags has **no** `Tags` key at all. `tags or []` handles that `None`.

```
2 bucket(s)
  learner-reports-demo           created 2026-12-13
  learner-logs-demo              created 2026-12-13
3 instance(s) in ap-south-1
  i-3252cc64a0c61e143  t3.micro   running  web-1
  i-66d18981e461b090b  t3.micro   running  web-2
  i-16319867df3e8ee9b  t3.large   stopped  batch
```

💡 Dates like `CreationDate` and `LaunchTime` are real Python `datetime` objects (in UTC), so `f"{created:%Y-%m-%d}"` works. To save a response as JSON, use `json.dumps(response, default=str)` — JSON has no date type.

---

## 5. Handling errors

▶️ Code: [`05_handling_errors.py`](05_handling_errors.py) · Run: `python lesson-17-aws-boto3-basics\05_handling_errors.py`

Almost every AWS error is a **`ClientError`**: the request reached AWS and AWS said no. The important part is the **error code**:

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

✅ **Compare codes, never message text** — messages can change; codes are part of the API. Handle the codes you expect, and **re-raise** the rest so real problems aren't hidden:

```python
except ClientError as error:
    code = error.response["Error"]["Code"]
    if code in ("404", "NoSuchBucket"):
        return "does not exist"
    if code in ("403", "AccessDenied"):
        return "exists but belongs to someone else (or you lack permission)"
    raise
```

The error families you'll meet:

| Exception | Meaning | When |
|---|---|---|
| `ClientError` | AWS refused the request | wrong ID, no permission, expired login, throttling |
| `ParamValidationError` | boto3 refused **before sending** | wrong parameter name or type |
| `NoCredentialsError` | no credentials found | not signed in |
| `NoRegionError` | no region set | no default region in your config |

```
ParamValidationError: Parameter validation failed:
Invalid type for parameter InstanceIds, value: i-0000000000000dead, type: <class 'str'>, valid types: <class 'list'>, <class 'tuple'>
```

💡 Throttling (`ThrottlingException`, `RequestLimitExceeded`) is a `ClientError` too — but boto3 already **retries it for you** (Section 7).

---

## 6. Pagination

▶️ Code: [`06_pagination.py`](06_pagination.py) · Run: `python lesson-17-aws-boto3-basics\06_pagination.py`

Many AWS APIs return results **one page at a time** (for example, up to 1,000 objects per call for S3, or 100 roles for IAM). **One call = one page.** If you forget this, your script silently works on part of the data.

The manual way — keep calling with the "marker" until there are no more pages:

```python
roles, kwargs = [], {"MaxItems": 2}
while True:
    page = iam.list_roles(**kwargs)
    roles += page["Roles"]
    if not page["IsTruncated"]:
        break
    kwargs["Marker"] = page["Marker"]
```

The easy way — a **paginator** runs that loop for you:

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

Each service names its "next page" field differently (`Marker`, `NextToken`, `ContinuationToken`…) — paginators hide that. ✅ **Rule:** when a method returns a list of things, check `client.can_paginate("method_name")`, and if it's `True`, use the paginator.

---

## 7. Real-world example: account inventory

▶️ Code: [`07_real_world_example.py`](07_real_world_example.py) · Run: `python lesson-17-aws-boto3-basics\07_real_world_example.py`

A classic first AWS script: **"What is running in my account, in every region?"** The most common surprise bill is a server someone started in another region and forgot.

```python
from botocore.config import Config

AWS_CONFIG = Config(connect_timeout=5, read_timeout=15,
                    retries={"mode": "standard", "max_attempts": 5})
ec2 = boto3.client("ec2", region_name=region, config=AWS_CONFIG)
```

`Config` sets **timeouts** (Lesson 14) and boto3's built-in **retries** with backoff for throttling and temporary errors (Lesson 12) — you don't write the retry loop yourself.

The script loops over every enabled region with a paginator, collects instances into plain dicts, lists S3 buckets, prints running instances (they cost money), and saves `output/inventory.json`:

```
Account ...9012: scanning 39 regions
EC2 instances: 4 {'running': 3, 'stopped': 1}
  RUNNING (costs money): ap-south-1 i-3252cc64a0c61e143 t3.micro web-1
  RUNNING (costs money): ap-south-1 i-66d18981e461b090b t3.micro web-2
  RUNNING (costs money): us-east-1 i-5a3ba819ca850d398 m5.large forgotten-test
S3 buckets   : 2
Saved        : output/inventory.json
```

Notice `forgotten-test` in `us-east-1` — a script that only checked the default region would never find it. The report keeps only the last 4 digits of the account ID: account IDs aren't secret, but there's no need to spread them around.

### 🌍 Where is this used in real projects?

| Script like this | Used for |
|---|---|
| inventory across regions | cost reviews, audits, finding forgotten resources |
| `get_caller_identity()` at start-up | logging *which* role a job ran as; failing fast if it's the wrong account |
| tag reading (`tags_to_dict`) | cost reports per team/project, "who owns this?" |
| paginators | any account with more than a handful of resources |
| `Config(retries=...)` | Lambda functions and CI jobs that call AWS many times |
| moto (practice mode) | **unit tests** for AWS code in CI — no account, no cost |

And for GenAI: in Phase 4 you'll create `boto3.client("bedrock-runtime")` and call `.converse(...)` — the same client, region, credentials, error and retry rules as here.

---

## ⚠️ Common mistakes

### 1. Not signed in
```
botocore.exceptions.NoCredentialsError: Unable to locate credentials
```
✅ Run `aws login`, then `aws sts get-caller-identity` to check.

### 2. No region set
```python
❌ boto3.client("ec2")       # with no default region configured
```
```
botocore.exceptions.NoRegionError: You must specify a region.
```
✅ `aws configure set region ap-south-1`, or `boto3.client("ec2", region_name="ap-south-1")`.

### 3. boto3 without the CRT extra, using `aws login`
```
botocore.exceptions.MissingDependencyException: Missing Dependency: Using the login credential provider requires an additional dependency. You will need to pip install "botocore[crt]" before proceeding.
```
✅ `python -m pip install "boto3[crt]"` (it's in this lesson's `requirements.txt`).

### 4. The login expired
```
botocore.exceptions.ClientError: An error occurred (ExpiredToken) when calling the GetCallerIdentity operation: The security token included in the request is expired
```
✅ `aws login` again. Sessions last up to 12 hours.

### 5. A typo in the method name
```python
❌ s3.list_bucket()
```
```
AttributeError: 'S3' object has no attribute 'list_bucket'. Did you mean: 'list_buckets'?
```
✅ Method names are the API names in `snake_case` — check the boto3 docs.

### 6. Wrong parameter type
```python
❌ ec2.describe_instances(InstanceIds="i-0123456789abcdef0")     # a string, not a list
```
```
ParamValidationError: Parameter validation failed:
Invalid type for parameter InstanceIds, value: i-0123456789abcdef0, type: <class 'str'>, valid types: <class 'list'>, <class 'tuple'>
```
✅ `InstanceIds=["i-0123456789abcdef0"]` — "Ids" means a list.

### 7. Looking in the wrong region 🔴 (no error, empty result!)
```python
❌ boto3.client("ec2", region_name="eu-west-1").describe_instances()
# {'Reservations': [], ...}   <- your servers are in ap-south-1
```
✅ Print `client.meta.region_name` when results look empty, or scan all regions (Section 7).

### 8. Forgetting pagination 🔴 (no error, missing data!)
```python
❌ roles = iam.list_roles()["Roles"]      # only the FIRST page
```
✅ `iam.get_paginator("list_roles").paginate()`.

### 9. Access keys in code 🔴 (no error, leaked keys!)
```python
❌ boto3.client("s3", aws_access_key_id="AKIA...", aws_secret_access_key="...")
```
✅ Never put credentials in code. Use `aws login` on your laptop and IAM roles inside AWS — your code then needs no credentials at all.

---

## Quick recap

| Concept | Example |
|---|---|
| Install | `python -m pip install "boto3[crt]"` |
| Sign in (laptop) | `aws login` → `aws sts get-caller-identity` |
| Client | `boto3.client("ec2", region_name="ap-south-1")` |
| Session | `boto3.Session(profile_name=..., region_name=...)` |
| Who am I | `boto3.client("sts").get_caller_identity()` |
| Client's region | `client.meta.region_name` |
| Nested response | `[i for r in resp["Reservations"] for i in r["Instances"]]` |
| Optional keys | `inst.get("Tags")`, `tags or []` |
| AWS error | `except ClientError as e: e.response["Error"]["Code"]` |
| All pages | `client.get_paginator("list_roles").paginate()` |
| Timeouts + retries | `Config(connect_timeout=5, read_timeout=15, retries={"mode": "standard", "max_attempts": 5})` |
| Practice / tests | `moto_server` + `AWS_ENDPOINT_URL` |

---

## 🏋️ Exercises

Create each file inside the `lesson-17-aws-boto3-basics` folder and run it — on real AWS (read-only) or in practice mode. Try first, then check the solution. The outputs below are from practice mode.

### Exercise 1 — A friendly "who am I" 🟢 Easy
Create `ex1_who_am_i.py`. Print the account with only the last 4 digits visible, the region, and a plain description of the identity, made from the ARN:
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

### Exercise 2 — Buckets by age 🟢 Easy
Create `ex2_bucket_ages.py`. List your buckets **oldest first**, with each one's age in days. Print `No buckets yet.` if there are none.

💡 `datetime.now(timezone.utc) - bucket["CreationDate"]` gives a `timedelta`; use `.days`.
```
learner-reports-demo           2026-12-13     0 days old
learner-logs-demo              2026-12-13     0 days old
Total: 2
```
✅ Solution: [`solutions/ex2_bucket_ages.py`](solutions/ex2_bucket_ages.py)

### Exercise 3 — An instance table 🟡 Medium
Create `ex3_instance_table.py`. Use a **paginator** to list the instances in one region (the default, or a region given as a command-line argument with `sys.argv`), sorted by name, and count them by state:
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
Create `ex4_friendly_errors.py` with `safe_call(method, **kwargs)` that returns `(result, None)` or `(None, "Code: helpful hint")`. Use a dict of hints for codes like `AccessDenied`, `UnauthorizedOperation`, `ExpiredToken`, `InvalidInstanceID.NotFound`, `404`; fall back to AWS's message for other codes. Also catch `NoCredentialsError` and `NoRegionError`.
```
existing call     -> OK
unknown instance  -> InvalidInstanceID.NotFound: no instance with that ID in this region - check the ID and region
bad instance id   -> InvalidInstanceID.NotFound: no instance with that ID in this region - check the ID and region
missing bucket    -> 404: not found
```
(On real AWS, `"server-1"` gives `InvalidInstanceID.Malformed` — moto is simpler than the real thing.)

💡 Pass the method without calling it: `safe_call(ec2.describe_regions)` — functions are objects too.

✅ Solution: [`solutions/ex4_friendly_errors.py`](solutions/ex4_friendly_errors.py)

### Exercise 5 — Running-cost check across all regions 🔴 Hard
Create `ex5_running_cost_check.py`. In every enabled region, find only **running** instances — let AWS filter with `Filters=[{"Name": "instance-state-name", "Values": ["running"]}]`. Estimate each one's monthly cost from a small price dict (`{"t3.micro": 0.0104, "m5.large": 0.096, ...}` USD/hour × 730), list types with no price, use a `Config` with timeouts and retries, and save `output/running_cost.json`.
```
ap-south-1   i-3252cc64a0c61e143   t3.micro  web-1           ~$   7.59/month
ap-south-1   i-66d18981e461b090b   t3.micro  web-2           ~$   7.59/month
us-east-1    i-5a3ba819ca850d398   m5.large  forgotten-test  ~$  70.08/month
3 running instance(s) in 39 regions, about $85.26/month
Saved: output/running_cost.json
```
💡 Prices differ by region and change over time — real tools use the AWS Pricing API or Cost Explorer. A rough table is fine for spotting surprises.

✅ Solution: [`solutions/ex5_running_cost_check.py`](solutions/ex5_running_cost_check.py)

---

➡️ **Next:** [Lesson 18](../lesson-18-boto3-s3-ec2/) — boto3 hands-on with **S3 and EC2**: upload and download files, presigned URLs, start and stop servers — with clean-up steps so nothing keeps costing money.
