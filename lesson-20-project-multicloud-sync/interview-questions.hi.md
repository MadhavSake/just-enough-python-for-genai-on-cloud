# Lesson 20 — Interview Questions और Answers

🌐 [English](interview-questions.md) | **हिंदी** · ⬅️ [Project पर वापस](README.hi.md)

Levels: 🟢 Basic · 🟡 Intermediate · 🔴 Tricky

---

### 1. यह sync tool कैसे काम करता है, समझाओ। 🟢

<details>
<summary>👀 Answer देखें</summary>

यह `config.yaml` load करता है (`${ENV}` values के साथ), source folder scan करता है (excluded patterns skip करके) और हर file का MD5 निकालता है। हर enabled target के लिए remote objects list करता है, plan बनाता है (new, changed, unchanged, delete), और — सिर्फ़ `--apply` के साथ — upload और delete करता है। हर target independent है, results JSON report में जाते हैं, और कोई target fail हो तो exit code 1 होता है।

</details>

---

### 2. सारे clouds को एक `Storage` interface के पीछे क्यों रखा? 🟢

<details>
<summary>👀 Answer देखें</summary>

Sync logic सिर्फ़ चार operations (list, upload, download, delete) पर depend करता है, किसी SDK पर नहीं। इससे नया cloud add करना आसान है (एक class), बिना cloud के test करना आसान है (`LocalStorage`), और बाकी छुए बिना एक implementation बदल सकते हो। यह adapter / "ports and adapters" pattern है।

</details>

---

### 3. Abstract base class क्या है, और `@abstractmethod` क्या देता है? 🟡

<details>
<summary>👀 Answer देखें</summary>

एक class (`abc.ABC` की subclass) जो contract define करती है पर खुद instantiate नहीं हो सकती। `@abstractmethod` वाले methods हर subclass को implement करने होते हैं; वरना object बनाते ही missing methods की list के साथ `TypeError` आता है — गलती तुरंत पकड़ी जाती है, backup के बीच में नहीं।

</details>

---

### 4. `@property` क्या करता है? 🟢

<details>
<summary>👀 Answer देखें</summary>

यह method को attribute की तरह पढ़ने देता है: `storage.uri()` की जगह `storage.uri`। दूसरे attributes से calculate होने वाली values के लिए useful। `()` के साथ call करने पर `TypeError: 'str' object is not callable` आता है।

</details>

---

### 5. Cloud-specific errors को एक `StorageError` में क्यों बदला? 🟡

<details>
<summary>👀 Answer देखें</summary>

ताकि callers cloud कोई भी हो, **एक** exception type handle करें — `main.py` को `ClientError` या `NotFound` के बारे में जानने की ज़रूरत नहीं। Debugging के लिए original `raise ... from error` से रखा जाता है। सिर्फ़ expected cloud errors बदले जाते हैं; programming bugs अब भी crash होते हैं।

</details>

---

### 6. Download किए बिना tool को कैसे पता चलता है कि file बदली? 🟡

<details>
<summary>👀 Answer देखें</summary>

यह size और MD5 compare करता है। Locally file hash करता है; remote पर दोनों clouds listing में MD5 देते हैं: S3 का ETag (hex, single-part uploads के लिए) और Cloud Storage का `md5_hash` (base64, hex में बदला गया)। MD5 न मिले, तो size पर fallback करता है।

</details>

---

### 7. S3 ETag कब MD5 नहीं होता? 🔴

<details>
<summary>👀 Answer देखें</summary>

Multipart uploads के लिए ETag part MD5s का MD5 और `-N` (parts की संख्या) होता है, और कुछ server-side encryption (SSE-KMS) के साथ भी यह content MD5 नहीं होता। `-` detect करो, size पर fallback करो, या अपना checksum store करो (S3 upload पर SHA-256/CRC checksums भी support करता है)।

</details>

---

### 8. MD5 1 MB chunks में क्यों निकालते हैं? 🟡

<details>
<summary>👀 Answer देखें</summary>

`read()` से पूरी file पढ़ने पर सब memory में load होता है — 10 GB की file के लिए 10 GB RAM चाहिए। Hash को एक बार में 1 MB देने से memory use बहुत कम रहता है और किसी भी size की file के लिए चलता है।

</details>

---

### 9. Planning और applying को अलग क्यों रखा? 🟢

<details>
<summary>👀 Answer देखें</summary>

`plan_sync` एक pure function है: dicts अंदर, `Plan` बाहर, कोई cloud calls नहीं। इससे free में dry run मिलता है, हर case test करना आसान होता है, और कुछ भी delete होने से पहले safety checks की जगह मिलती है। `terraform plan` / `apply` जैसा ही idea।

</details>

---

### 10. Dry run default क्यों है? 🟢

<details>
<summary>👀 Answer देखें</summary>

Data बदलने या delete करने वाले tools को खतरनाक action explicit बनाना चाहिए। Default dry run exactly दिखाता है कि क्या होगा; सहमत होने पर ही `--apply` add करते हो। इससे गलत folder, target या config से होने वाले accidents रुकते हैं।

</details>

---

### 11. Backup को गलती से mass delete होने से कैसे बचाते हैं? 🔴

<details>
<summary>👀 Answer देखें</summary>

पूछे बिना कभी delete मत करो (default `delete_extra: false`); पहले dry run; एक guard जो source empty होने पर या plan के X% से ज़्यादा remote files delete करने पर मना करे; bucket versioning या soft delete ताकि files वापस मिल सकें; और routine runs के लिए बिना delete permission वाले least-privilege credentials।

</details>

---

### 12. इस project में factory क्या है और क्यों use करते हैं? 🟡

<details>
<summary>👀 Answer देखें</summary>

`make_storage(target)` config से provider पढ़कर सही `Storage` subclass return करता है। यह अकेली जगह है जो जानती है कि कौन सी classes exist करती हैं, और हर SDK सिर्फ़ ज़रूरत पड़ने पर import करता है — इसलिए GCS-only setup को boto3 नहीं चाहिए।

</details>

---

### 13. Config में `${ENV_VARS}` क्यों use करते हैं? 🟢

<details>
<summary>👀 Answer देखें</summary>

Same config file हर environment में चलती है; सिर्फ़ environment variables अलग होते हैं (laptop, CI, production)। Bucket names और दूसरी environment-specific values code और git से बाहर रहती हैं, 12-factor app idea के हिसाब से।

</details>

---

### 14. बिना cloud के cloud code कैसे test करते हैं? 🟡

<details>
<summary>👀 Answer देखें</summary>

कई layers: `plan_sync` जैसे pure functions plain dicts से test; पूरा flow test करने के लिए same interface की fake/local implementation (`LocalStorage`); SDK code के लिए moto और Cloud Storage emulator जैसे emulators; और real sandbox account पर कुछ end-to-end checks।

</details>

---

### 15. एक failing target बाकियों को क्यों नहीं रोकना चाहिए? 🟢

<details>
<summary>👀 Answer देखें</summary>

अलग clouds के backups independent हैं। Google Cloud down हो, तो भी S3 और local copies बननी चाहिए। हर target अपने `try` में चलता है; failures report होते हैं और exit code non-zero होता है ताकि monitoring को पता चले।

</details>

---

### 16. Object keys में हमेशा `/` क्यों होना चाहिए? 🟡

<details>
<summary>👀 Answer देखें</summary>

Object storage keys strings हैं और S3/GCS folder separator के रूप में `/` use करते हैं। Windows पर `str(path)` `docs\a.md` देता है, जो `docs/a.md` से अलग object बनाता और comparisons तोड़ देता। `Path.as_posix()` हर OS पर `/` देता है।

</details>

---

### 17. हज़ारों files के लिए यह tool fast कैसे बनाओगे? 🔴

<details>
<summary>👀 Answer देखें</summary>

Thread pool (`concurrent.futures.ThreadPoolExecutor`) से parallel upload करो, क्योंकि uploads ज़्यादातर network का wait करते हैं; clients reuse करो; size और modification time से keyed local hashes cache करो ताकि unchanged files फिर से hash न हों; और बड़ी files के लिए multipart/resumable uploads use करो (ऐसी checksum strategy के साथ जो फिर भी काम करे)।

</details>

---

### 18. इसे production में चलाने के लिए क्या add करोगे? 🟡

<details>
<summary>👀 Answer देखें</summary>

इसे schedule पर चलाओ (cron, Cloud Scheduler, EventBridge), user login की जगह role/service account के साथ; structured logging; non-zero exit codes पर alerts; bucket versioning और lifecycle rules; delete guard; retries SDK clients में पहले से हैं; और समय-समय पर restore test।

</details>

---

### 19. दो clouds में backup ही क्यों? 🔴

<details>
<summary>👀 Answer देखें</summary>

किसी provider के बड़े outage, account lockout या एक account में गलती से delete से protection; आसान migration और कम lock-in; और कभी-कभी rules जो specific जगहों पर copies माँगते हैं। Cost है extra storage और दोनों को sync रखना — जिसे यह tool automate करता है।

</details>

---

### 20. यह project GenAI से कैसे जुड़ता है? 🟢

<details>
<summary>👀 Answer देखें</summary>

RAG apps documents के एक knowledge base से जवाब देते हैं। वो documents आम तौर पर एक bucket में रहते हैं जिससे vector index बनता है (Bedrock Knowledge Bases S3 से पढ़ते हैं, Vertex AI RAG Cloud Storage से)। उस bucket को आपके source folder के साथ sync — और backed up — रखना exactly यही tool है।

</details>
