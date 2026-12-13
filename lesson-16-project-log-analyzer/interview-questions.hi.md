# Lesson 16 — Interview Questions और Answers

🌐 [English](interview-questions.md) | **हिंदी** · ⬅️ [Project पर वापस](README.hi.md)

Levels: 🟢 Basic · 🟡 Intermediate · 🔴 Tricky

---

### 1. यह log analyzer कैसे काम करता है, समझाओ। 🟢

<details>
<summary>👀 Answer देखें</summary>

यह `config.yaml` load और validate करता है, हर `*.log` file को `LogEntry` objects में read करता है (bad lines skip), problems को normalized pattern से group और rank करता है, secrets redact करके short prompt बनाता है, AI से root causes पूछता है (timeout और retries के साथ), और `report.md` और `summary.json` लिखता है। AI step fail हो, तो भी report लिखी जाती है।

</details>

---

### 2. Program को एक file की जगह कई modules में क्यों बाँटा? 🟢

<details>
<summary>👀 Answer देखें</summary>

हर module का एक job है, इसलिए read, test और change करना आसान है। हर एक अकेले run हो सकता है, `log_parser` किसी दूसरे tool में reuse हो सकता है, या parser को छुए बिना `ai_client` को Bedrock client से बदल सकते हैं। Bugs ढूँढना भी आसान होता है।

</details>

---

### 3. `config.yaml` में क्या जाता है और `.env` में क्या? क्यों? 🟢

<details>
<summary>👀 Answer देखें</summary>

`config.yaml` में वो settings जो share और commit करने के लिए safe हैं (folders, levels, model name, timeouts)। `.env` में **secrets** (API keys) होते हैं और वो `.gitignore` में है। Committed file में रखे secrets leak होते हैं; cloud पर वो Secrets Manager / Secret Manager में जाते हैं।

</details>

---

### 4. Config के paths config file के relative क्यों resolve होते हैं? 🟡

<details>
<summary>👀 Answer देखें</summary>

ताकि program किसी भी folder से run करो, काम करे। `sample_logs` जैसा plain relative path **current working directory** के against resolve होता है, जो आपके terminal, scheduler और CI job में अलग-अलग होती है।

</details>

---

### 5. `check_config` raise करने से पहले सारी problems collect क्यों करता है? 🟡

<details>
<summary>👀 Answer देखें</summary>

ताकि user सब कुछ एक बार में fix कर सके, हर setting के लिए fix-run-fail बार-बार न करना पड़े। यह clear list के साथ एक `ConfigError` raise करता है — कोई raw `KeyError` या stack trace नहीं।

</details>

---

### 6. Parser bad data को कैसे handle करता है? 🟡

<details>
<summary>👀 Answer देखें</summary>

गलत shape वाली lines `None` return करती हैं और skipped में **count** होती हैं (ताकि format बदले तो पता चले); empty lines ignore होती हैं; `errors="replace"` अजीब bytes संभालता है; सिर्फ़ pattern से match होने वाली files read होती हैं। एक bad line कभी पूरी report नहीं रोकती।

</details>

---

### 7. Grouping से पहले messages normalize क्यों करते हैं? 🟡

<details>
<summary>👀 Answer देखें</summary>

Messages सिर्फ़ ids और values में अलग होते हैं (`Job 881`, `Job 882`)। Numbers को `<n>` और `key=value` की values को `<v>` से बदलने पर वो count के साथ एक group बन जाते हैं, जिससे असली pattern दिखता है और AI prompt short रहता है।

</details>

---

### 8. Problems को count से पहले severity से rank क्यों करते हैं? 🔴

<details>
<summary>👀 Answer देखें</summary>

सिर्फ़ count करने से rare पर serious events छुप जाते हैं: एक `CRITICAL` OOMKilled crash तीन warnings से ज़्यादा important है। Sort key `(-level, -count, first_seen)` पहले सबसे serious, फिर सबसे frequent, फिर सबसे पहले वाली रखता है (जो अक्सर root cause के सबसे करीब होती है)।

</details>

---

### 9. AI को raw log files क्यों नहीं भेजते? 🟢

<details>
<summary>👀 Answer देखें</summary>

Cost (हर token के पैसे लगते हैं), context limits (बड़े logs fit नहीं होते), quality (focused summary से better answers मिलते हैं) और privacy (raw logs में emails, tokens और customer data होता है)।

</details>

---

### 10. `redact()` क्या करता है और इसकी limits क्या हैं? 🟡

<details>
<summary>👀 Answer देखें</summary>

Text machine से बाहर जाने से पहले यह emails, `token=`/`password=`/`secret=` values और `sk-` style keys को placeholders से बदलता है। यह एक simple word-based filter है: दूसरे formats में secrets miss कर सकता है। Production में stricter rules या PII-detection service use करो, और शुरू से ही कम sensitive data log करो।

</details>

---

### 11. कौन से AI errors retry होते हैं और कौन से नहीं? क्यों? 🟡

<details>
<summary>👀 Answer देखें</summary>

Retry: `429` (rate limit), `500/502/503/504` (temporary server problems), connection errors और timeouts — ये बाद में succeed हो सकते हैं। Retry नहीं: `400`, `401`, `403`, `404` — bad request या गलत key हर बार same तरह fail होगी, इसलिए client तुरंत `AIError` raise करता है।

</details>

---

### 12. Client retries के बीच कितना wait करता है? 🟡

<details>
<summary>👀 Answer देखें</summary>

Server का `Retry-After` header number हो तो वही use करता है; वरना exponential backoff: 1, 2, 4… seconds। `max_retries` के बाद रुककर `AIError` raise करता है। Production code अक्सर random jitter add करता है, ताकि बहुत से clients एक ही moment पर retry न करें।

</details>

---

### 13. हर request में timeout क्यों है? 🟢

<details>
<summary>👀 Answer देखें</summary>

इसके बिना server hang हो तो `requests` हमेशा wait कर सकता है, और scheduled job कभी finish नहीं होगा। Timeout hang को `Timeout` error में बदल देता है, जिसे retry या report किया जा सकता है।

</details>

---

### 14. यहाँ graceful degradation क्या है? 🔴

<details>
<summary>👀 Answer देखें</summary>

AI summary optional है। Key नहीं, AI disabled, या calls बार-बार fail — तो `ask_ai()` `(None, reason)` return करता है और report फिर भी note के साथ लिखी जाती है। Helper service down हो, तब भी monitoring tool चलता रहना चाहिए — असल में तभी उसकी सबसे ज़्यादा ज़रूरत होती है।

</details>

---

### 15. Mock AI server के against test क्यों करते हैं? 🟡

<details>
<summary>👀 Answer देखें</summary>

यह free, offline, fast और **predictable** है: आप जानबूझकर `503`, `401` या connection error ला सकते हो और अपनी retry और error handling check कर सकते हो। Real APIs के पैसे लगते हैं, rate limits होती हैं और हर बार अलग answer देती हैं। Real projects automated tests में यही idea use करते हैं।

</details>

---

### 16. Markdown और JSON दोनों reports क्यों लिखते हैं? 🟡

<details>
<summary>👀 Answer देखें</summary>

Markdown **लोगों** के लिए है (GitHub, ticket या chat में readable)। JSON **programs** के लिए है (dashboard, alert rule, दूसरी script)। दोनों same data से बनते हैं, इसलिए कभी अलग नहीं होते।

</details>

---

### 17. Exit code क्या है और `main()` एक return क्यों करता है? 🟢

<details>
<summary>👀 Answer देखें</summary>

Program end होने पर जो number वापस देता है: `0` मतलब success, बाकी कुछ भी मतलब failure। `sys.exit(main(...))` इसे आगे pass करता है, ताकि scheduler, shell script या CI pipeline जान सके कि run काम किया या नहीं।

</details>

---

### 18. यह tool AWS पर कैसे चलाओगे? 🔴

<details>
<summary>👀 Answer देखें</summary>

Logs CloudWatch Logs या S3 से; code एक Lambda function में, जो schedule (EventBridge) या CloudWatch alarm से trigger हो; settings environment variables या SSM Parameter Store में; AI call Amazon Bedrock को, Lambda के IAM role से (store करने के लिए कोई API key नहीं); report Slack पर post या S3 में save। Google Cloud पर: Cloud Logging, Cloud Run jobs, Secret Manager और Vertex AI।

</details>

---

### 19. ऐसे tool में AI cost कैसे control करोगे? 🔴

<details>
<summary>👀 Answer देखें</summary>

Raw data नहीं, summaries भेजो; token budget set करके prompt को उसमें fit करो; identical prompts के answers cache करो; routine runs के लिए छोटा, सस्ता model use करो; max output length set करो; और AI को तभी call करो जब नई problems हों।

</details>

---

### 20. Production में use करने से पहले क्या improve करोगे? 🔴

<details>
<summary>👀 Answer देखें</summary>

`print` की जगह `logging` module; `parse_line`, `normalize` और `redact` के लिए unit tests; बहुत बड़ी files को memory में रखने की जगह stream करना; log format configurable बनाना; retries में jitter; और `sys.path` edit करने की जगह code को package के रूप में install करना।

</details>
