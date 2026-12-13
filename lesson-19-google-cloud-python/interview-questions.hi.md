# Lesson 19 — Interview Questions और Answers

🌐 [English](interview-questions.md) | **हिंदी** · ⬅️ [Lesson पर वापस](README.hi.md)

Levels: 🟢 Basic · 🟡 Intermediate · 🔴 Tricky

---

### 1. Application Default Credentials (ADC) क्या है? 🟢

<details>
<summary>👀 Answer देखें</summary>

Google Cloud client libraries का credentials automatically ढूँढने का तरीका। ये order में check करती हैं: `GOOGLE_APPLICATION_CREDENTIALS` file, `gcloud auth application-default login` से बनी file, और machine का attached service account। Code credentials का ज़िक्र नहीं करता, इसलिए laptop पर और cloud में बिना बदले चलता है।

</details>

---

### 2. `gcloud auth login` और `gcloud auth application-default login` में क्या फ़र्क है? 🟡

<details>
<summary>👀 Answer देखें</summary>

`gcloud auth login` खुद **gcloud CLI** को sign in कराता है। `gcloud auth application-default login` वो **ADC file** बनाता है जो client libraries (Python, Java, Terraform…) use करती हैं। Python code को दूसरा वाला चाहिए।

</details>

---

### 3. Google Cloud project क्या है? 🟢

<details>
<summary>👀 Answer देखें</summary>

Resources, APIs, permissions और billing का container। हर bucket और VM किसी project का होता है। Project delete (shut down) करने से उसके अंदर का सब कुछ हट जाता है, इसलिए हर environment या experiment के लिए अलग project एक अच्छी safety boundary है।

</details>

---

### 4. Service account keys को discourage क्यों करते हैं, और उनकी जगह क्या use करते हैं? 🟡

<details>
<summary>👀 Answer देखें</summary>

JSON key एक long-lived secret है जो leak हो सकता है और delete होने तक valid रहता है। Locally अपने user account के साथ ADC, Google Cloud में code के लिए attached service account, robot की permissions चाहिए तो service account impersonation, और CI व दूसरे clouds के लिए Workload Identity Federation use करो।

</details>

---

### 5. APIs enable क्यों करनी पड़ती हैं, और न करो तो क्या होता है? 🟢

<details>
<summary>👀 Answer देखें</summary>

Project में हर service की API default रूप से off होती है। Disabled API call करने पर `403 Forbidden` आता है, "... API has not been used in project ... or it is disabled" जैसे message के साथ। `gcloud services enable SERVICE.googleapis.com` से enable करो।

</details>

---

### 6. Cloud Storage और S3 के terms एक-दूसरे से कैसे match होते हैं? 🟢

<details>
<summary>👀 Answer देखें</summary>

Bucket ↔ bucket (दोनों globally unique names), blob ↔ object, blob name ↔ key, `gs://` ↔ `s3://`, labels ↔ tags, signed URL ↔ presigned URL। दोनों में flat namespace है जहाँ "folders" सिर्फ़ name prefixes हैं।

</details>

---

### 7. Uniform bucket-level access और public access prevention क्या करते हैं? 🟡

<details>
<summary>👀 Answer देखें</summary>

**Uniform bucket-level access** per-object ACLs बंद करता है, ताकि access सिर्फ़ IAM से control हो — समझना और audit करना आसान। **Public access prevention = enforced** bucket या उसके objects को public करने की हर कोशिश block करता है।

</details>

---

### 8. `client.bucket(name)` और `client.get_bucket(name)` में क्या फ़र्क है? 🟡

<details>
<summary>👀 Answer देखें</summary>

`client.bucket(name)` सिर्फ़ एक local Python object बनाता है — कोई API call नहीं, exist करता है या नहीं, यह check नहीं। `client.get_bucket(name)` API call करता है, bucket की properties load करता है, और bucket न हो तो `NotFound` raise करता है। सिर्फ़ upload या download के लिए handle चाहिए, तो पहला use करो।

</details>

---

### 9. Google Cloud Python libraries में pagination कैसे काम करता है? 🟢

<details>
<summary>👀 Answer देखें</summary>

List methods iterators return करते हैं, जो loop करते समय अगला page automatically fetch करते हैं, इसलिए paginators की ज़रूरत नहीं। `delimiter="/"` के साथ iterator का `.prefixes` set iterate करते **समय** भरता है — इसे loop के बाद पढ़ो।

</details>

---

### 10. Errors boto3 से कैसे अलग हैं? 🟡

<details>
<summary>👀 Answer देखें</summary>

boto3 एक `ClientError` raise करता है और आप code पढ़ते हो। Google Cloud libraries `google.api_core.exceptions` से हर HTTP status की specific class raise करती हैं — `NotFound`, `Conflict`, `Forbidden`, `PreconditionFailed`… — एक hierarchy में (`NotFound` → `ClientError` → `GoogleAPICallError`)। आप class से catch करते हो।

</details>

---

### 11. `if_generation_match=0` क्या करता है, और यह useful क्यों है? 🔴

<details>
<summary>👀 Answer देखें</summary>

हर object version का एक generation number होता है। `if_generation_match=0` से request तभी succeed होती है जब उस name का **कोई** object न हो; वरना `412 PreconditionFailed` से fail होती है। इससे गलती से overwrite और concurrent writers के बीच race conditions रुकती हैं। `if_generation_match=<n>` तभी update करता है जब आपके version n पढ़ने के बाद किसी ने object न बदला हो।

</details>

---

### 12. Cloud Storage library में retries और timeouts कैसे काम करते हैं? 🟡

<details>
<summary>👀 Answer देखें</summary>

Safe (idempotent) operations default रूप से exponential backoff के साथ retry होते हैं। आप हर call में `retry=` (जैसे total budget के लिए `DEFAULT_RETRY.with_timeout(30)`) और `timeout=` (हर HTTP request के लिए) pass कर सकते हो।

</details>

---

### 13. अपने user login से signed URL क्यों नहीं बना सकते? 🟡

<details>
<summary>👀 Answer देखें</summary>

Signing के लिए private key चाहिए। `gcloud auth application-default login` वाले user credentials में सिर्फ़ tokens होते हैं। Service account use करो: service account के रूप में चलने वाला code IAM Credentials API (`signBlob`) से sign कर सकता है, या locally किसी service account को impersonate कर सकते हो।

</details>

---

### 14. Image family क्या है, और क्यों use करते हैं? 🟢

<details>
<summary>👀 Answer देखें</summary>

एक name जो हमेशा किसी series की newest image की तरफ़ point करता है, जैसे `debian-cloud/debian-12`। `ImagesClient().get_from_family(...)` current image return करता है, इसलिए हर update के साथ बदलने वाले image names hard-code किए बिना आप हमेशा patched OS boot करते हो।

</details>

---

### 15. Compute Engine में long-running operation क्या है और उसका wait कैसे करते हैं? 🟡

<details>
<summary>👀 Answer देखें</summary>

Create, stop, start और delete तुरंत एक **operation** object return करते हैं, जबकि काम चलता रहता है। `operation.result(timeout=...)` काम खत्म होने तक रुकता है और fail हो तो raise करता है — boto3 waiters जैसा।

</details>

---

### 16. Compute Engine VM का status `TERMINATED` दिखता है। क्या यह deleted है? क्या पैसे लगते हैं? 🔴

<details>
<summary>👀 Answer देखें</summary>

नहीं — `TERMINATED` मतलब **stopped**। CPU/RAM charge नहीं, पर उसकी persistent disks के पैसे लगते रहते हैं और उसे फिर start कर सकते हैं। यह सिर्फ़ `delete` से हटता है (`auto_delete=True` disks उसके साथ जाती हैं)। AWS में "terminated" मतलब deleted — classic multi-cloud confusion।

</details>

---

### 17. सारे zones में VMs कैसे list करते हैं? 🟡

<details>
<summary>👀 Answer देखें</summary>

`InstancesClient().aggregated_list(request=AggregatedListInstancesRequest(project=...))` हर zone के `(zone, InstancesScopedList)` pairs return करता है, automatically paged — AWS के regions पर loop की जगह एक call।

</details>

---

### 18. Google Cloud में labels के rules क्या हैं? 🟢

<details>
<summary>👀 Answer देखें</summary>

Labels key/value pairs हैं। Keys lowercase letter से शुरू होनी चाहिए; keys और values में lowercase letters, digits, `_` और `-` हो सकते हैं, max 63 characters। ये cost reports (billing export label से group करता है), filtering और automation के लिए use होते हैं।

</details>

---

### 19. एक tool AWS और Google Cloud दोनों के साथ कैसे चलाओगे? 🔴

<details>
<summary>👀 Answer देखें</summary>

हर cloud को same छोटे interface के पीछे रखो (जैसे `upload`, `download`, `list` वाली `Storage` class), एक implementation boto3 से और एक google-cloud-storage से, config से चुना हुआ। Errors को अपनी exceptions में map करो, और cloud-specific details (regions, labels vs tags) implementations के अंदर रखो।

</details>

---

### 20. GenAI के लिए Google Cloud कैसे use होता है? 🟢

<details>
<summary>👀 Answer देखें</summary>

Vertex AI Gemini और दूसरे models host करता है; training data, RAG documents और batch prediction inputs/outputs Cloud Storage (`gs://` paths) में रहते हैं; code Cloud Run, GKE या Compute Engine पर attached service accounts और ADC के साथ चलता है।

</details>
