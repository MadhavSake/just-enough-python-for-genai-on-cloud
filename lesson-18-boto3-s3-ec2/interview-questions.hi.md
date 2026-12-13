# Lesson 18 — Interview Questions और Answers

🌐 [English](interview-questions.md) | **हिंदी** · ⬅️ [Lesson पर वापस](README.hi.md)

Levels: 🟢 Basic · 🟡 Intermediate · 🔴 Tricky

---

### 1. S3 में bucket, object और key क्या हैं? 🟢

<details>
<summary>👀 Answer देखें</summary>

**Bucket** एक globally unique name वाला container है, जो एक region में रहता है। **Object** एक file और उसका metadata है। **Key** bucket के अंदर object का पूरा name है, जैसे `reports/2026/12/summary.json`।

</details>

---

### 2. क्या S3 में folders होते हैं? 🟢

<details>
<summary>👀 Answer देखें</summary>

नहीं। Keys flat strings हैं; `/` बस एक character है। Tools same **prefix** वाली keys को group करके folders *दिखाते* हैं। `Delimiter="/"` के साथ `list_objects_v2` वो groups `CommonPrefixes` के रूप में return करता है।

</details>

---

### 3. `upload_file` vs `put_object` — कौन सा कब use करें? 🟢

<details>
<summary>👀 Answer देखें</summary>

`upload_file` **disk का path** लेता है और बड़ी files के लिए automatically multipart upload (parallel में) use करता है। `put_object` **memory के bytes** लेता है और एक request भेजता है (max 5 GB)। Files के लिए `upload_file`, Python में बने data के लिए `put_object`।

</details>

---

### 4. Upload करते समय `ContentType` क्यों set करना चाहिए? 🟡

<details>
<summary>👀 Answer देखें</summary>

Browsers और tools इसी से तय करते हैं कि file को कैसे handle करें। इसके बिना object generic binary type के रूप में store होता है, इसलिए shared report खुलने की जगह download होती है, और JSON API शायद सही parse न हो।

</details>

---

### 5. बड़े bucket के सारे objects कैसे list करते हैं? 🟡

<details>
<summary>👀 Answer देखें</summary>

`s3.get_paginator("list_objects_v2").paginate(Bucket=..., Prefix=...)` use करो, क्योंकि हर call ज़्यादा से ज़्यादा 1,000 keys return करता है। `page.get("Contents", [])` use करो — page में objects न हों तो key होती ही नहीं।

</details>

---

### 6. Presigned URL क्या है? 🟢

<details>
<summary>👀 Answer देखें</summary>

आपके credentials से signed एक URL, जो **जिसके पास भी हो** उसे **एक** object पर **एक** S3 operation (जैसे GET या PUT) का temporary access देता है, जब तक expire न हो। इससे bucket public किए या credentials share किए बिना private files share कर सकते हो या uploads ले सकते हो।

</details>

---

### 7. Presigned URLs के risks और limits क्या हैं? 🔴

<details>
<summary>👀 Answer देखें</summary>

URL जिसके पास भी है, expire होने तक use कर सकता है, इसलिए `ExpiresIn` short रखो और URLs log मत करो। यह signing credentials से ज़्यादा नहीं चल सकता (temporary credentials इसे पहले खत्म कर देते हैं)। Presigned PUT file size limit नहीं कर सकता — conditions वाला presigned POST use करो, या upload के बाद check करो। इसे बनाने में AWS call नहीं होती, इसलिए use होने तक यह missing key के लिए भी "काम" करता है।

</details>

---

### 8. S3 data को private कैसे रखते हैं? 🟢

<details>
<summary>👀 Answer देखें</summary>

**Block Public Access** on रखो (2023 से नए buckets में default), IAM policies से access दो, short presigned URLs से share करो, और default encryption at rest पर rely करो। सिर्फ़ एक file share करने के लिए bucket कभी public मत करो।

</details>

---

### 9. S3 lifecycle rule क्या है और क्यों use करते हैं? 🟡

<details>
<summary>👀 Answer देखें</summary>

Bucket की एक setting, जिससे S3 किसी prefix या tag के objects को कुछ days बाद automatically **delete** (Expiration) या सस्ते storage classes में **move** (Transition) करता है। इससे बिना किसी script या cron job के costs हमेशा बढ़ती नहीं रहतीं।

</details>

---

### 10. जिस bucket में objects हैं, उसे कैसे delete करते हैं? 🟡

<details>
<summary>👀 Answer देखें</summary>

पहले bucket empty होना चाहिए। Paginator से objects list करो और `delete_objects` (हर call में 1,000 keys तक) से delete करो, फिर `delete_bucket` call करो। Versioning enabled हो, तो सारे object **versions** और delete markers भी delete करने होंगे।

</details>

---

### 11. `us-east-1` में `create_bucket` अलग behave क्यों करता है? 🟡

<details>
<summary>👀 Answer देखें</summary>

`us-east-1` S3 का original default region है, इसलिए वहाँ `LocationConstraint` **नहीं** भेजना होता (भेजने पर `InvalidLocationConstraint`)। बाकी हर region में यह भेजना **ज़रूरी** है, वरना `IllegalLocationConstraintException` आता है।

</details>

---

### 12. AMI क्या है, और उसकी ID hard-code क्यों नहीं करनी चाहिए? 🟢

<details>
<summary>👀 Answer देखें</summary>

Amazon Machine Image वो disk image है जिससे instance boot होता है। IDs हर region में अलग होती हैं और हर update के साथ बदलती हैं, इसलिए hard-coded IDs break होती हैं या पुरानी, unpatched images launch करती हैं। Latest ID public SSM parameters से ढूँढो (जैसे `/aws/service/ami-amazon-linux-latest/...`)।

</details>

---

### 13. Instance को stop और terminate करने में क्या फ़र्क है? 🟢

<details>
<summary>👀 Answer देखें</summary>

**Stop**: server बंद होता है; compute charge नहीं, पर उसकी EBS disk का bill आता रहता है और वो रहती है, और आप उसे फिर start कर सकते हो। **Terminate**: server और (default रूप से) उसकी root disk हमेशा के लिए delete हो जाते हैं।

</details>

---

### 14. Waiter क्या है, और यह `time.sleep()` से बेहतर क्यों है? 🟡

<details>
<summary>👀 Answer देखें</summary>

Waiter (`client.get_waiter("instance_running").wait(...)`) सही describe call को तब तक poll करता है जब तक resource किसी state तक न पहुँचे, और limit में न पहुँचे तो `WaiterError` raise करता है। `sleep` या तो बहुत ज़्यादा wait करता है या कम, और कोई clear error नहीं देता।

</details>

---

### 15. Script कभी server चलता न छोड़े, यह कैसे पक्का करते हैं? 🟡

<details>
<summary>👀 Answer देखें</summary>

काम को `try`/`finally` में रखो और `finally` में terminate करो; हर बनाए resource को tag करो; ऐसी clean-up script रखो जो बचा हुआ सामान **tag से** ढूँढे; budget alert set करो; और production में auto-stop schedules या infrastructure-as-code use करो जो सब कुछ destroy कर सके।

</details>

---

### 16. EC2 calls में `DryRun=True` क्या करता है? 🟡

<details>
<summary>👀 Answer देखें</summary>

EC2 action किए बिना check करता है कि आपको वो करने की **permission** है या नहीं। Allowed हो तो code `DryRunOperation` वाला `ClientError` raise करता है; न हो तो `UnauthorizedOperation`। Permissions test करने और automation में "preview" modes के लिए useful।

</details>

---

### 17. IAM policy developers को बड़े bill के risk के बिना servers launch कैसे करने दे सकती है? 🔴

<details>
<summary>👀 Answer देखें</summary>

**Conditions** से limit करो: `ec2:RunInstances` सिर्फ़ छोटे types (`ec2:InstanceType`) के लिए और सिर्फ़ ज़रूरी tag के साथ (`aws:RequestTag/...`) allow करो; `CreateTags` सिर्फ़ launch के दौरान (`ec2:CreateAction`); stop/terminate सिर्फ़ उस tag वाले resources पर (`aws:ResourceTag/...`); S3 को name prefix वाले buckets तक limit करो। ऊपर से budgets और service quotas जोड़ो।

</details>

---

### 18. Web app user uploads के लिए presigned PUT URLs क्यों use करेगा? 🔴

<details>
<summary>👀 Answer देखें</summary>

Browser **सीधे** S3 पर upload करता है, इसलिए आपका server बड़ी file के bytes handle ही नहीं करता: कम bandwidth, memory और cost, और बेहतर scaling। Server user check करके सिर्फ़ एक specific key के लिए short-lived URL बनाता है, फिर upload के बाद object (size, type) validate करता है।

</details>

---

### 19. बचे हुए resources saved IDs की जगह tag से क्यों ढूँढते हैं? 🟡

<details>
<summary>👀 Answer देखें</summary>

Script save करने से पहले crash हो जाए या state file delete हो जाए, तो saved IDs खो जाती हैं। Tags **AWS में resource पर** रहते हैं, इसलिए tag filter (`tag:CreatedBy=learner`) वो सब ढूँढ लेता है जो tool ने कभी बनाया। Tags से cost reports और permissions भी चलती हैं।

</details>

---

### 20. GenAI projects में S3 कैसे use होता है? 🟢

<details>
<summary>👀 Answer देखें</summary>

यह RAG के **source documents** (जिन्हें chunk और embed करके vector store में डाला जाता है), prompt templates, evaluation datasets, model outputs और reports, और batch inference jobs (जैसे Bedrock batch) की input/output files store करता है। Presigned URLs से apps generated files users को safely दिखा पाते हैं।

</details>
