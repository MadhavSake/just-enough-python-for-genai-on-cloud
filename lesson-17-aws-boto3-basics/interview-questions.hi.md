# Lesson 17 — Interview Questions और Answers

🌐 [English](interview-questions.md) | **हिंदी** · ⬅️ [Lesson पर वापस](README.hi.md)

Levels: 🟢 Basic · 🟡 Intermediate · 🔴 Tricky

---

### 1. boto3 क्या है, और botocore से इसका क्या relation है? 🟢

<details>
<summary>👀 Answer देखें</summary>

**boto3** Python के लिए AWS SDK है: इससे Python code AWS services call कर पाता है। यह **botocore** पर बना है, जो lower-level library है और credentials, request signing, retries और service definitions संभालती है; AWS CLI भी botocore पर बना है। Code में आप boto3 use करते हो, और exceptions व `Config` botocore से import करते हो।

</details>

---

### 2. Client, session और resource में क्या फ़र्क है? 🟢

<details>
<summary>👀 Answer देखें</summary>

**Client** एक region में एक service का object है, जिसमें हर API operation के लिए एक method है। **Session** settings (credentials, profile, region) रखता है और clients बनाता है। **Resource** एक पुराना object-style interface है; AWS इसमें अब features add नहीं करता, इसलिए clients prefer करो।

</details>

---

### 3. boto3 credentials किस order में ढूँढता है? 🟡

<details>
<summary>👀 Answer देखें</summary>

मोटे तौर पर: code में pass किए parameters → environment variables → profiles/config (`aws configure sso`, `aws login`, shared credentials file) → जिस compute पर चल रहा है उसका IAM role (EC2 instance profile, ECS task role, Lambda execution role)। जो पहले मिले, वही use करता है। इसी वजह से same code laptop पर और Lambda में credentials का ज़िक्र किए बिना चलता है।

</details>

---

### 4. Long-term access keys risky क्यों हैं, और उनकी जगह क्या use करना चाहिए? 🟡

<details>
<summary>👀 Answer देखें</summary>

जब तक कोई delete न करे, ये valid रहती हैं, इसलिए commit, screenshot या log में leak हुई key लंबे समय तक misuse हो सकती है। **Temporary** credentials use करो: laptops पर `aws login` या IAM Identity Center (`aws configure sso`), और AWS या CI में चलने वाले code के लिए **IAM roles** (जैसे GitHub Actions OIDC)।

</details>

---

### 5. `aws login` क्या करता है? 🟢

<details>
<summary>👀 Answer देखें</summary>

यह आपके AWS Management Console sign-in (root, IAM user या federation) से CLI और SDKs को **temporary credentials** देता है, जो automatically refresh होते हैं; session 12 hours तक चलता है। कुछ भी permanent store नहीं होता। इसके लिए AWS CLI 2.32.0+ चाहिए, और boto3 को `crt` extra चाहिए। IAM users को `SignInLocalDevelopmentAccess` policy चाहिए।

</details>

---

### 6. Root user क्या है और उसे कैसे protect करते हैं? 🟢

<details>
<summary>👀 Answer देखें</summary>

Account के email से बनी identity; यह सब कुछ कर सकती है, account close करना भी। MFA on करो, इसके लिए कभी access keys मत बनाओ, और daily काम के लिए IAM user या Identity Center user use करो।

</details>

---

### 7. Least privilege क्या है? 🟢

<details>
<summary>👀 Answer देखें</summary>

किसी identity को सिर्फ़ वो permissions देना जो task को चाहिए। जैसे `ReadOnlyAccess` वाला learning user कुछ create या delete नहीं कर सकता, इसलिए कोई bug पैसे खर्च नहीं करा सकता या चीज़ें break नहीं कर सकता।

</details>

---

### 8. `sts.get_caller_identity()` क्या return करता है, और कब use करते हैं? 🟢

<details>
<summary>👀 Answer देखें</summary>

Use हो रहे credentials का account ID, ARN और user/role ID। इसे कोई permission नहीं चाहिए और यह free है। "गलत account / गलत role" problems debug करने और यह log करने के लिए use करो कि job किस identity से चला।

</details>

---

### 9. ARN क्या है? 🟢

<details>
<summary>👀 Answer देखें</summary>

Amazon Resource Name: किसी भी AWS resource का unique name, `arn:partition:service:region:account-id:resource` form में, जैसे `arn:aws:iam::123456789012:user/learner` (IAM global है, इसलिए region खाली है)।

</details>

---

### 10. Resources होते हुए भी script कभी-कभी empty list क्यों return करती है? 🟡

<details>
<summary>👀 Answer देखें</summary>

आम तौर पर **गलत region**: ज़्यादातर resources regional होते हैं और client सिर्फ़ अपना region देखता है। दूसरे कारण: गलत account/profile, या ऐसे filters जो कुछ match नहीं करते। `client.meta.region_name` और `get_caller_identity()` check करो।

</details>

---

### 11. boto3 में AWS errors कैसे handle करते हैं? 🟡

<details>
<summary>👀 Answer देखें</summary>

`botocore.exceptions.ClientError` catch करो और `error.response["Error"]["Code"]` पढ़ो। जिन codes की उम्मीद है उन्हें handle करो (जैसे `NoSuchBucket`, `AccessDenied`) और बाकी re-raise करो। Message text नहीं, codes compare करो। अलग से: `ParamValidationError` (गलत parameters, कभी भेजे नहीं गए), `NoCredentialsError`, `NoRegionError`।

</details>

---

### 12. `ClientError` और `ParamValidationError` में क्या फ़र्क है? 🟡

<details>
<summary>👀 Answer देखें</summary>

`ParamValidationError` boto3 **भेजने से पहले** raise करता है, जब किसी parameter का name या type गलत हो। `ClientError` का मतलब है कि request **AWS तक पहुँची** और AWS ने मना कर दिया (not found, access denied, throttled…)।

</details>

---

### 13. Pagination क्या है और boto3 में इसे कैसे handle करते हैं? 🟡

<details>
<summary>👀 Answer देखें</summary>

कई list/describe APIs results एक बार में एक page return करती हैं। सिर्फ़ एक response पढ़ा, तो चुपचाप data miss होता है। `client.get_paginator("operation").paginate(...)` use करो, जो next-page token आपके लिए follow करता है; `client.can_paginate("operation")` बताता है कि paginator है या नहीं।

</details>

---

### 14. क्या boto3 failed calls retry करता है? इसे कैसे configure करते हैं? 🟡

<details>
<summary>👀 Answer देखें</summary>

हाँ: throttling और temporary errors को exponential backoff के साथ retry करता है। `botocore.config.Config(retries={"mode": "standard", "max_attempts": 5}, connect_timeout=5, read_timeout=15)` से configure करो और client बनाते समय `config=` pass करो। Modes: `legacy` (पुराना behaviour), `standard` (current versions में default), `adaptive` (client की तरफ़ rate-limit भी करता है)।

</details>

---

### 15. Python में filter करने की जगह `Filters` parameter क्यों use करें? 🟡

<details>
<summary>👀 Answer देखें</summary>

AWS अपनी तरफ़ filter करता है, इसलिए कम data वापस आता है: fast, कम pages और कम API calls (कम throttling)। जैसे `Filters=[{"Name": "instance-state-name", "Values": ["running"]}]`।

</details>

---

### 16. AWS tags list के रूप में क्यों आते हैं, और उनके साथ कैसे काम करते हैं? 🟢

<details>
<summary>👀 Answer देखें</summary>

API tags को `[{"Key": ..., "Value": ...}]` के रूप में return करती है। इन्हें एक बार convert कर लो: `{t["Key"]: t["Value"] for t in tags or []}`। `.get("Tags")` use करो, क्योंकि बिना tags वाले resources में `Tags` key नहीं होती।

</details>

---

### 17. Real AWS account के बिना boto3 code कैसे test करते हैं? 🔴

<details>
<summary>👀 Answer देखें</summary>

**moto** use करो: unit tests में `@mock_aws` decorator, या किसी भी script के लिए `moto_server` के साथ `AWS_ENDPOINT_URL`। Specific responses fake करने के लिए `botocore.stub.Stubber` भी use कर सकते हो। Tests free, fast और safe हो जाते हैं — पर moto AWS से simple है (error codes और edge cases अलग हो सकते हैं), इसलिए important paths को real sandbox account पर भी test करो।

</details>

---

### 18. पूरे account में पैसे खाने वाले resources कैसे ढूँढोगे? 🔴

<details>
<summary>👀 Answer देखें</summary>

`ec2.describe_regions()` पर loop करो, हर region के लिए client बनाओ, paginators और server-side filters use करो, और results collect करो; `Config` में timeouts और retries set करो; access errors देने वाले regions skip करो। Real cost data के लिए Cost Explorer या AWS Budgets; organisations के लिए AWS Config या Resource Explorer regions में search करते हैं।

</details>

---

### 19. आपकी script laptop पर चलती है पर Lambda में AccessDenied से fail होती है। क्यों? 🔴

<details>
<summary>👀 Answer देखें</summary>

Laptop पर यह **आपकी** identity से चलती है; Lambda में function के **execution role** से चलती है, जिसमें शायद वो permission नहीं है। `get_caller_identity()` log करो, error message पढ़ो (उसमें action का नाम होता है), और exactly वही action role की policy में add करो।

</details>

---

### 20. इस lesson की कौन सी boto3 calls के पैसे लगते हैं? 🟢

<details>
<summary>👀 Answer देखें</summary>

किसी के नहीं। `describe…`, `list…` और `get_caller_identity` API calls free हैं। AWS **resources** (running instances, stored data, data transfer) और कुछ per-request services (जैसे S3 requests, AI model tokens) के पैसे लेता है — इसलिए resources बनाने के बाद clean-up ज़रूरी है।

</details>
