# Lesson 18 — Interview Questions & Answers

🌐 **English** | [हिंदी](interview-questions.hi.md) · ⬅️ [Back to lesson](README.md)

Levels: 🟢 Basic · 🟡 Intermediate · 🔴 Tricky

---

### 1. What are a bucket, an object and a key in S3? 🟢

<details>
<summary>👀 Show answer</summary>

A **bucket** is a container with a globally unique name, living in one region. An **object** is a file plus its metadata. The **key** is the object's full name inside the bucket, e.g. `reports/2026/12/summary.json`.

</details>

---

### 2. Does S3 have folders? 🟢

<details>
<summary>👀 Show answer</summary>

No. Keys are flat strings; `/` is just a character. Tools *show* folders by grouping keys with the same **prefix**. With `Delimiter="/"`, `list_objects_v2` returns those groups as `CommonPrefixes`.

</details>

---

### 3. `upload_file` vs `put_object` — when do you use which? 🟢

<details>
<summary>👀 Show answer</summary>

`upload_file` takes a **path on disk** and automatically uses multipart upload (in parallel) for large files. `put_object` takes **bytes in memory** and sends one request (max 5 GB). Use `upload_file` for files, `put_object` for data you built in Python.

</details>

---

### 4. Why should you set `ContentType` when uploading? 🟡

<details>
<summary>👀 Show answer</summary>

Browsers and tools use it to decide how to handle the file. Without it, the object is stored as a generic binary type, so a shared report downloads instead of opening, and a JSON API might not be parsed correctly.

</details>

---

### 5. How do you list all objects in a large bucket? 🟡

<details>
<summary>👀 Show answer</summary>

Use `s3.get_paginator("list_objects_v2").paginate(Bucket=..., Prefix=...)`, because each call returns at most 1,000 keys. Use `page.get("Contents", [])` — the key is missing when a page has no objects.

</details>

---

### 6. What is a presigned URL? 🟢

<details>
<summary>👀 Show answer</summary>

A URL signed with your credentials that gives **anyone who has it** temporary access to **one** S3 operation on **one** object (e.g. GET or PUT) until it expires. It lets you share private files or accept uploads without making the bucket public or sharing credentials.

</details>

---

### 7. What are the risks and limits of presigned URLs? 🔴

<details>
<summary>👀 Show answer</summary>

Anyone with the URL can use it until it expires, so keep `ExpiresIn` short and don't log URLs. It can't outlive the signing credentials (temporary credentials end it early). A presigned PUT can't limit file size — use a presigned POST with conditions, or check after upload. Creating it makes no AWS call, so it "works" even for a missing key until it's used.

</details>

---

### 8. How do you keep S3 data private? 🟢

<details>
<summary>👀 Show answer</summary>

Keep **Block Public Access** on (the default for new buckets since 2023), grant access with IAM policies, share with short presigned URLs, and rely on default encryption at rest. Never make a bucket public just to share a file.

</details>

---

### 9. What is an S3 lifecycle rule and why use one? 🟡

<details>
<summary>👀 Show answer</summary>

A bucket setting that makes S3 automatically **delete** objects (Expiration) or **move** them to cheaper storage classes (Transition) after some days, for a prefix or tag. It keeps costs from growing forever without any script or cron job.

</details>

---

### 10. How do you delete a bucket that has objects in it? 🟡

<details>
<summary>👀 Show answer</summary>

A bucket must be empty first. List objects with a paginator and delete them with `delete_objects` (up to 1,000 keys per call), then call `delete_bucket`. With versioning enabled you must also delete all object **versions** and delete markers.

</details>

---

### 11. Why does `create_bucket` behave differently in `us-east-1`? 🟡

<details>
<summary>👀 Show answer</summary>

`us-east-1` is S3's original default region, so you must **not** send a `LocationConstraint` there (sending one gives `InvalidLocationConstraint`). In every other region you **must** send it, or you get `IllegalLocationConstraintException`.

</details>

---

### 12. What is an AMI, and why shouldn't you hard-code its ID? 🟢

<details>
<summary>👀 Show answer</summary>

An Amazon Machine Image is the disk image an instance boots from. IDs differ per region and change with every update, so hard-coded IDs break or launch outdated, unpatched images. Look up the latest from the public SSM parameters (e.g. `/aws/service/ami-amazon-linux-latest/...`).

</details>

---

### 13. What is the difference between stopping and terminating an instance? 🟢

<details>
<summary>👀 Show answer</summary>

**Stop**: the server shuts down; no compute charge, but its EBS disk is still billed and kept, and you can start it again. **Terminate**: the server and (by default) its root disk are deleted permanently.

</details>

---

### 14. What is a waiter, and why is it better than `time.sleep()`? 🟡

<details>
<summary>👀 Show answer</summary>

A waiter (`client.get_waiter("instance_running").wait(...)`) polls the right describe call until a resource reaches a state, and raises `WaiterError` if it doesn't within a limit. `sleep` either waits too long or not long enough and gives no clear error.

</details>

---

### 15. How do you make sure a script never leaves a server running? 🟡

<details>
<summary>👀 Show answer</summary>

Wrap the work in `try`/`finally` and terminate in `finally`; tag every resource you create; have a clean-up script that finds leftovers **by tag**; set a budget alert; and, in production, use auto-stop schedules or infrastructure-as-code that can destroy everything.

</details>

---

### 16. What does `DryRun=True` do in EC2 calls? 🟡

<details>
<summary>👀 Show answer</summary>

EC2 checks whether you are **allowed** to do the action without doing it. If allowed, it raises a `ClientError` with code `DryRunOperation`; if not, `UnauthorizedOperation`. Useful for testing permissions and for "preview" modes in automation.

</details>

---

### 17. How can an IAM policy let developers launch servers without risking a huge bill? 🔴

<details>
<summary>👀 Show answer</summary>

Limit by **conditions**: allow `ec2:RunInstances` only for small types (`ec2:InstanceType`) and only with a required tag (`aws:RequestTag/...`); allow `CreateTags` only during launch (`ec2:CreateAction`); allow stop/terminate only on resources with that tag (`aws:ResourceTag/...`); limit S3 to buckets with a name prefix. Add budgets and service quotas on top.

</details>

---

### 18. Why would a web app use presigned PUT URLs for user uploads? 🔴

<details>
<summary>👀 Show answer</summary>

The browser uploads **directly** to S3, so your server never handles large file bytes: less bandwidth, memory and cost, and better scaling. The server only creates a short-lived URL for one specific key after checking the user, then validates the object (size, type) after upload.

</details>

---

### 19. Why find leftover resources by tag instead of by saved IDs? 🟡

<details>
<summary>👀 Show answer</summary>

Saved IDs are lost when a script crashes before saving or the state file is deleted. Tags live **on the resource in AWS**, so a tag filter (`tag:CreatedBy=learner`) finds everything the tool ever created. Tags also drive cost reports and permissions.

</details>

---

### 20. How is S3 used in GenAI projects? 🟢

<details>
<summary>👀 Show answer</summary>

It stores the **source documents** for RAG (which are chunked and embedded into a vector store), prompt templates, evaluation datasets, model outputs and reports, and the input/output files of batch inference jobs (e.g. Bedrock batch). Presigned URLs let apps show generated files to users safely.

</details>
