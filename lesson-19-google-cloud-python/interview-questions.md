# Lesson 19 — Interview Questions & Answers

🌐 **English** | [हिंदी](interview-questions.hi.md) · ⬅️ [Back to lesson](README.md)

Levels: 🟢 Basic · 🟡 Intermediate · 🔴 Tricky

---

### 1. What are Application Default Credentials (ADC)? 🟢

<details>
<summary>👀 Show answer</summary>

The way Google Cloud client libraries find credentials automatically. They check, in order: the `GOOGLE_APPLICATION_CREDENTIALS` file, the file created by `gcloud auth application-default login`, and the attached service account of the machine. Code never mentions credentials, so it runs unchanged on a laptop and in the cloud.

</details>

---

### 2. What's the difference between `gcloud auth login` and `gcloud auth application-default login`? 🟡

<details>
<summary>👀 Show answer</summary>

`gcloud auth login` signs in the **gcloud CLI** itself. `gcloud auth application-default login` creates the **ADC file** that client libraries (Python, Java, Terraform…) use. Python code needs the second one.

</details>

---

### 3. What is a Google Cloud project? 🟢

<details>
<summary>👀 Show answer</summary>

The container for resources, APIs, permissions and billing. Every bucket and VM belongs to a project. Deleting (shutting down) a project removes everything in it, so a separate project per environment or experiment is a good safety boundary.

</details>

---

### 4. Why are service account keys discouraged, and what do you use instead? 🟡

<details>
<summary>👀 Show answer</summary>

A JSON key is a long-lived secret that can leak and stays valid until deleted. Use ADC with your user account locally, the attached service account for code in Google Cloud, service account impersonation when you need a robot's permissions, and Workload Identity Federation for CI and other clouds.

</details>

---

### 5. Why do you have to enable APIs, and what happens if you don't? 🟢

<details>
<summary>👀 Show answer</summary>

Each service's API is off by default in a project. Calling a disabled API returns `403 Forbidden` with a message like "... API has not been used in project ... or it is disabled". Enable it with `gcloud services enable SERVICE.googleapis.com`.

</details>

---

### 6. How do Cloud Storage and S3 terms map to each other? 🟢

<details>
<summary>👀 Show answer</summary>

Bucket ↔ bucket (both globally unique names), blob ↔ object, blob name ↔ key, `gs://` ↔ `s3://`, labels ↔ tags, signed URL ↔ presigned URL. Both have flat namespaces where "folders" are just name prefixes.

</details>

---

### 7. What do uniform bucket-level access and public access prevention do? 🟡

<details>
<summary>👀 Show answer</summary>

**Uniform bucket-level access** turns off per-object ACLs, so access is controlled only by IAM — simpler to reason about and audit. **Public access prevention = enforced** blocks any attempt to make the bucket or its objects public.

</details>

---

### 8. What is the difference between `client.bucket(name)` and `client.get_bucket(name)`? 🟡

<details>
<summary>👀 Show answer</summary>

`client.bucket(name)` only creates a local Python object — no API call, no check that it exists. `client.get_bucket(name)` calls the API, loads the bucket's properties, and raises `NotFound` if it doesn't exist. Use the first when you just need a handle to upload or download.

</details>

---

### 9. How does pagination work in the Google Cloud Python libraries? 🟢

<details>
<summary>👀 Show answer</summary>

List methods return iterators that fetch the next page automatically as you loop, so you don't need paginators. With `delimiter="/"`, the iterator's `.prefixes` set is filled **while** you iterate — read it after the loop.

</details>

---

### 10. How are errors different from boto3? 🟡

<details>
<summary>👀 Show answer</summary>

boto3 raises one `ClientError` and you read the code. Google Cloud libraries raise a specific class per HTTP status from `google.api_core.exceptions` — `NotFound`, `Conflict`, `Forbidden`, `PreconditionFailed`… — in a hierarchy (`NotFound` → `ClientError` → `GoogleAPICallError`). You catch by class.

</details>

---

### 11. What does `if_generation_match=0` do, and why is it useful? 🔴

<details>
<summary>👀 Show answer</summary>

Every object version has a generation number. `if_generation_match=0` makes the request succeed only if **no** object exists with that name; otherwise it fails with `412 PreconditionFailed`. It prevents accidental overwrites and race conditions between concurrent writers. `if_generation_match=<n>` updates only if nobody changed the object since you read version n.

</details>

---

### 12. How do retries and timeouts work in the Cloud Storage library? 🟡

<details>
<summary>👀 Show answer</summary>

Safe (idempotent) operations are retried by default with exponential backoff. You can pass `retry=` (e.g. `DEFAULT_RETRY.with_timeout(30)` for a total budget) and `timeout=` (per HTTP request) to each call.

</details>

---

### 13. Why can't you create a signed URL with your user login? 🟡

<details>
<summary>👀 Show answer</summary>

Signing needs a private key. User credentials from `gcloud auth application-default login` only contain tokens. Use a service account: code running as a service account can sign through the IAM Credentials API (`signBlob`), or locally you can impersonate a service account.

</details>

---

### 14. What is an image family, and why use it? 🟢

<details>
<summary>👀 Show answer</summary>

A name that always points to the newest image in a series, e.g. `debian-cloud/debian-12`. `ImagesClient().get_from_family(...)` returns the current one, so you always boot a patched OS without hard-coding image names that change with every update.

</details>

---

### 15. What is a long-running operation in Compute Engine and how do you wait for it? 🟡

<details>
<summary>👀 Show answer</summary>

Create, stop, start and delete return an **operation** object immediately while the work continues. `operation.result(timeout=...)` blocks until it finishes and raises if it failed — similar to boto3 waiters.

</details>

---

### 16. A Compute Engine VM shows status `TERMINATED`. Is it deleted? Does it cost money? 🔴

<details>
<summary>👀 Show answer</summary>

No — `TERMINATED` means **stopped**. There's no CPU/RAM charge, but its persistent disks still cost money and it can be started again. It's removed only by `delete` (with `auto_delete=True` disks go with it). In AWS, "terminated" means deleted — a classic multi-cloud confusion.

</details>

---

### 17. How do you list VMs in all zones? 🟡

<details>
<summary>👀 Show answer</summary>

`InstancesClient().aggregated_list(request=AggregatedListInstancesRequest(project=...))` returns `(zone, InstancesScopedList)` pairs for every zone, paged automatically — one call instead of AWS's loop over regions.

</details>

---

### 18. What are the rules for labels in Google Cloud? 🟢

<details>
<summary>👀 Show answer</summary>

Labels are key/value pairs. Keys must start with a lowercase letter; keys and values may contain lowercase letters, digits, `_` and `-`, max 63 characters. They're used for cost reports (billing export groups by label), filtering and automation.

</details>

---

### 19. How would you make one tool work with both AWS and Google Cloud? 🔴

<details>
<summary>👀 Show answer</summary>

Put each cloud behind the same small interface (e.g. a `Storage` class with `upload`, `download`, `list`), with one implementation using boto3 and one using google-cloud-storage, chosen by config. Map errors to your own exceptions, and keep cloud-specific details (regions, labels vs tags) inside the implementations.

</details>

---

### 20. How is Google Cloud used for GenAI? 🟢

<details>
<summary>👀 Show answer</summary>

Vertex AI hosts Gemini and other models; training data, RAG documents and batch prediction inputs/outputs live in Cloud Storage (`gs://` paths); code runs on Cloud Run, GKE or Compute Engine using attached service accounts and ADC.

</details>
