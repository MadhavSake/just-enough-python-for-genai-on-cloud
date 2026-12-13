# Lesson 17 — Interview Questions & Answers

🌐 **English** | [हिंदी](interview-questions.hi.md) · ⬅️ [Back to lesson](README.md)

Levels: 🟢 Basic · 🟡 Intermediate · 🔴 Tricky

---

### 1. What is boto3, and how is it related to botocore? 🟢

<details>
<summary>👀 Show answer</summary>

**boto3** is the AWS SDK for Python: it lets Python code call AWS services. It is built on **botocore**, the lower-level library that handles credentials, request signing, retries and the service definitions; the AWS CLI is built on botocore too. In code you use boto3, and import exceptions and `Config` from botocore.

</details>

---

### 2. What is the difference between a client, a session and a resource? 🟢

<details>
<summary>👀 Show answer</summary>

A **client** is an object for one service in one region, with one method per API operation. A **session** holds settings (credentials, profile, region) and creates clients. A **resource** is an older object-style interface; AWS no longer adds features to it, so prefer clients.

</details>

---

### 3. In what order does boto3 look for credentials? 🟡

<details>
<summary>👀 Show answer</summary>

Roughly: parameters passed in code → environment variables → profiles/config (`aws configure sso`, `aws login`, the shared credentials file) → the IAM role of the compute it runs on (EC2 instance profile, ECS task role, Lambda execution role). It uses the first one it finds. Because of this, the same code runs on a laptop and in Lambda without mentioning credentials.

</details>

---

### 4. Why are long-term access keys risky, and what should you use instead? 🟡

<details>
<summary>👀 Show answer</summary>

They stay valid until someone deletes them, so a key leaked in a commit, screenshot or log can be abused for a long time. Use **temporary** credentials: `aws login` or IAM Identity Center (`aws configure sso`) on laptops, and **IAM roles** for code running in AWS or CI (e.g. GitHub Actions OIDC).

</details>

---

### 5. What does `aws login` do? 🟢

<details>
<summary>👀 Show answer</summary>

It uses your AWS Management Console sign-in (root, IAM user or federation) to give the CLI and SDKs **temporary credentials** that refresh automatically; the session lasts up to 12 hours. Nothing permanent is stored. It needs AWS CLI 2.32.0+, and boto3 needs the `crt` extra to use it. IAM users need the `SignInLocalDevelopmentAccess` policy.

</details>

---

### 6. What is the root user and how do you protect it? 🟢

<details>
<summary>👀 Show answer</summary>

The identity created with the account's email; it can do everything, including closing the account. Turn on MFA, never create access keys for it, and use an IAM user or Identity Center user for daily work.

</details>

---

### 7. What is least privilege? 🟢

<details>
<summary>👀 Show answer</summary>

Giving an identity only the permissions a task needs. For example, a learning user with `ReadOnlyAccess` can't create or delete anything, so a bug can't cost money or break things.

</details>

---

### 8. What does `sts.get_caller_identity()` return, and when do you use it? 🟢

<details>
<summary>👀 Show answer</summary>

The account ID, the ARN and the user/role ID of the credentials in use. It needs no permissions and is free. Use it to debug "wrong account / wrong role" problems and to log which identity a job ran as.

</details>

---

### 9. What is an ARN? 🟢

<details>
<summary>👀 Show answer</summary>

An Amazon Resource Name: a unique name for any AWS resource, in the form `arn:partition:service:region:account-id:resource`, e.g. `arn:aws:iam::123456789012:user/learner` (IAM is global, so the region is empty).

</details>

---

### 10. Why does a script sometimes return an empty list even though you have resources? 🟡

<details>
<summary>👀 Show answer</summary>

Usually the **wrong region**: most resources are regional and a client only sees its own region. Other causes: the wrong account/profile, or filters that match nothing. Check `client.meta.region_name` and `get_caller_identity()`.

</details>

---

### 11. How do you handle AWS errors in boto3? 🟡

<details>
<summary>👀 Show answer</summary>

Catch `botocore.exceptions.ClientError` and read `error.response["Error"]["Code"]`. Handle the codes you expect (e.g. `NoSuchBucket`, `AccessDenied`) and re-raise the rest. Compare codes, not message text. Separately: `ParamValidationError` (bad parameters, never sent), `NoCredentialsError`, `NoRegionError`.

</details>

---

### 12. What is the difference between `ClientError` and `ParamValidationError`? 🟡

<details>
<summary>👀 Show answer</summary>

`ParamValidationError` is raised by boto3 **before** sending, when a parameter has the wrong name or type. `ClientError` means the request **reached AWS** and AWS refused it (not found, access denied, throttled…).

</details>

---

### 13. What is pagination and how do you handle it in boto3? 🟡

<details>
<summary>👀 Show answer</summary>

Many list/describe APIs return results one page at a time. If you read only one response you silently miss data. Use `client.get_paginator("operation").paginate(...)`, which follows the next-page token for you; `client.can_paginate("operation")` tells you if one exists.

</details>

---

### 14. Does boto3 retry failed calls? How do you configure it? 🟡

<details>
<summary>👀 Show answer</summary>

Yes: it retries throttling and temporary errors with exponential backoff. Configure it with `botocore.config.Config(retries={"mode": "standard", "max_attempts": 5}, connect_timeout=5, read_timeout=15)` and pass `config=` when creating the client. Modes: `legacy` (the old behaviour), `standard` (the default in current versions), `adaptive` (also rate-limits on the client side).

</details>

---

### 15. Why use the `Filters` parameter instead of filtering in Python? 🟡

<details>
<summary>👀 Show answer</summary>

AWS filters on its side, so less data comes back: faster, fewer pages and fewer API calls (less throttling). E.g. `Filters=[{"Name": "instance-state-name", "Values": ["running"]}]`.

</details>

---

### 16. Why do AWS tags come as a list, and how do you work with them? 🟢

<details>
<summary>👀 Show answer</summary>

The API returns tags as `[{"Key": ..., "Value": ...}]`. Convert them once: `{t["Key"]: t["Value"] for t in tags or []}`. Use `.get("Tags")`, because resources without tags have no `Tags` key.

</details>

---

### 17. How do you test boto3 code without a real AWS account? 🔴

<details>
<summary>👀 Show answer</summary>

Use **moto**: either the `@mock_aws` decorator in unit tests, or `moto_server` plus `AWS_ENDPOINT_URL` for any script. You can also use `botocore.stub.Stubber` to fake specific responses. Tests become free, fast and safe — but moto is simpler than AWS (error codes and edge cases can differ), so also test important paths against a real sandbox account.

</details>

---

### 18. How would you find resources that cost money across a whole account? 🔴

<details>
<summary>👀 Show answer</summary>

Loop over `ec2.describe_regions()`, create a client per region, use paginators and server-side filters, and collect results; set `Config` timeouts and retries; skip regions that return access errors. For real cost data use Cost Explorer or AWS Budgets; for organisations, AWS Config or Resource Explorer search across regions.

</details>

---

### 19. Your script works on your laptop but fails in Lambda with AccessDenied. Why? 🔴

<details>
<summary>👀 Show answer</summary>

On the laptop it runs with **your** identity; in Lambda it runs with the function's **execution role**, which probably lacks the permission. Log `get_caller_identity()`, read the error message (it names the action), and add exactly that action to the role's policy.

</details>

---

### 20. Which boto3 calls in this lesson cost money? 🟢

<details>
<summary>👀 Show answer</summary>

None of them. `describe…`, `list…` and `get_caller_identity` API calls are free. AWS charges for **resources** (running instances, stored data, data transfer) and some per-request services (e.g. S3 requests, AI model tokens) — so creating resources needs clean-up.

</details>
