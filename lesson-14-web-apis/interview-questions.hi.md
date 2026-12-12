# Lesson 14 — Interview Questions और Answers

🌐 [English](interview-questions.md) | **हिंदी** · ⬅️ [Lesson पर वापस](README.hi.md)

Levels: 🟢 Basic · 🟡 Intermediate · 🔴 Tricky

---

### 1. API क्या है? REST API क्या है? 🟢

<details>
<summary>👀 Answer देखें</summary>

**API** programs के एक-दूसरे से बात करने का defined तरीका है। **REST API** एक web API है जो HTTP use करती है: resources के URLs होते हैं (`/users/1`), उन पर HTTP methods (`GET`, `POST`, `PUT`, `DELETE`) से काम करते हैं, और data आम तौर पर JSON में exchange होता है।

</details>

---

### 2. Main HTTP methods कौन से हैं? 🟢

<details>
<summary>👀 Answer देखें</summary>

| Method | Purpose | Body होती है? |
|---|---|---|
| `GET` | read | नहीं |
| `POST` | create / process | हाँ |
| `PUT` | replace | हाँ |
| `PATCH` | कुछ हिस्सा update | हाँ |
| `DELETE` | remove | आम तौर पर नहीं |

</details>

---

### 3. Status code ranges का क्या मतलब है? 🟢

<details>
<summary>👀 Answer देखें</summary>

- `2xx`: success (`200` OK, `201` Created, `204` No Content)
- `3xx`: redirect
- `4xx`: **client** error, आपकी request गलत है (`400`, `401`, `403`, `404`, `429`)
- `5xx`: **server** error (`500`, `502`, `503`, `504`)

</details>

---

### 4. `401` और `403` में क्या difference है? 🟡

<details>
<summary>👀 Answer देखें</summary>

- `401 Unauthorized`: server को नहीं पता कि आप कौन हैं, key/token missing या invalid है
- `403 Forbidden`: server जानता है कि आप कौन हैं, लेकिन आपको यह करने की **permission नहीं** है

</details>

---

### 5. क्या `requests` `404` या `500` response पर exception raise करता है? 🟡

<details>
<summary>👀 Answer देखें</summary>

नहीं। Response उस status code के साथ normally वापस आता है। किसी भी `4xx`/`5xx` पर `requests.HTTPError` raise करने के लिए `response.raise_for_status()` call करें, या `response.ok` / `response.status_code` खुद check करें।

</details>

---

### 6. `params=`, `data=` और `json=` में क्या difference है? 🟡

<details>
<summary>👀 Answer देखें</summary>

- `params=`: **URL** में query string की तरह add होता है (`?userId=2`)
- `data=`: body में **form** की तरह जाता है (`application/x-www-form-urlencoded`)
- `json=`: body में **JSON** की तरह जाता है, और `Content-Type: application/json` set करता है

AI APIs समेत ज़्यादातर modern APIs `json=` expect करती हैं।

</details>

---

### 7. हमेशा timeout क्यों set करना चाहिए? 🟢

<details>
<summary>👀 Answer देखें</summary>

`requests` में **कोई default timeout नहीं** है। Server कभी answer न दे, तो आपका program हमेशा wait करता रहता है। Scheduled job या web app में एक अटकी हुई call सब कुछ block कर सकती है। `timeout=(connect, read)` से अलग-अलग limits set कर सकते हैं।

</details>

---

### 8. API call करते समय कौन से errors retry करने चाहिए? 🟡

<details>
<summary>👀 Answer देखें</summary>

**Retry करें:** timeouts, connection errors, `429` (rate limit), `500`, `502`, `503`, `504`।
**Retry न करें:** `400`, `401`, `403`, `404`, ये हर बार same तरीके से fail होंगे।
Exponential backoff, attempts की maximum limit use करें, और `Retry-After` header का पालन करें।

</details>

---

### 9. Rate limiting क्या है? Client को `429` कैसे handle करना चाहिए? 🟡

<details>
<summary>👀 Answer देखें</summary>

APIs limit करती हैं कि आप per second/minute कितनी requests भेज सकते हैं। Limit पार करने पर वे `429 Too Many Requests` return करती हैं, अक्सर `Retry-After` header के साथ, जो बताता है कि कितना wait करना है। Client को कम से कम उतना wait करना चाहिए, backoff के साथ retry करना चाहिए, और ideally अपना request rate **धीमा** करना चाहिए।

</details>

---

### 10. Bearer token क्या है? 🟢

<details>
<summary>👀 Answer देखें</summary>

`Authorization: Bearer <token>` header में भेजा जाने वाला token (अक्सर API key)। "Bearer" का मतलब है *जिसके पास यह token है, उसे access मिलता है*। इसलिए इसे secret रखना, सिर्फ़ HTTPS पर भेजना, और कभी code में commit न करना ज़रूरी है।

</details>

---

### 11. `requests.Session` क्या है और इसे क्यों use करें? 🟡

<details>
<summary>👀 Answer देखें</summary>

Session अपनी सारी requests के लिए **settings** (API key जैसे headers, cookies) रखता है और **TCP connection reuse** करता है (connection pooling)। Same host को बहुत सारी calls के लिए, यह हर बार `requests.get()` call करने से simple और काफ़ी fast है।

</details>

---

### 12. `requests` में exception hierarchy क्या है? 🔴

<details>
<summary>👀 Answer देखें</summary>

सारे errors `requests.RequestException` से inherit करते हैं, जैसे:
- `requests.ConnectionError`: connect नहीं हो पाया
- `requests.Timeout`: time पर answer नहीं आया (`ConnectTimeout`, `ReadTimeout`)
- `requests.HTTPError`: `raise_for_status()` से
- `requests.JSONDecodeError`: non-JSON content पर `.json()` से

`requests.RequestException` catch करने से ये सब catch हो जाते हैं।

</details>

---

### 13. Idempotency क्या है? Retries के लिए यह क्यों matter करती है? 🔴

<details>
<summary>👀 Answer देखें</summary>

कोई operation **idempotent** है अगर उसे दो बार करने का असर एक बार करने जैसा ही हो। `GET`, `PUT` और `DELETE` idempotent हैं; `POST` आम तौर पर नहीं। ऐसे `POST` को retry करना जो असल में succeed हो गया था (लेकिन उसका response खो गया), duplicates बना सकता है, जैसे दो payments या दो servers। कई APIs retries को safe बनाने के लिए **idempotency key** header accept करती हैं।

</details>

---

### 14. Pagination क्या है? 🟡

<details>
<summary>👀 Answer देखें</summary>

APIs बड़ी lists को **pages** में return करती हैं (जैसे एक बार में 100 items)। अगला page `page=2`, `offset=100` जैसे parameters से, या पिछले response के `next_token`/`next` link से माँगते हैं, और तब तक loop चलाते हैं जब तक और pages न बचें। Cloud SDKs (boto3 "paginators") यह आपके लिए करते हैं।

</details>

---

### 15. f-string से URL बनाने की जगह `params=` क्यों use करें? 🟢

<details>
<summary>👀 Answer देखें</summary>

`params=` values को सही तरीके से **URL-encode** करता है: spaces, `&`, `#`, `/` और non-English characters। हाथ से बना URL इन characters वाली value पर टूट जाता है (या उससे भी बुरा, उसका मतलब बदल जाता है)।

</details>

---

### 16. HTTP और HTTPS में क्या difference है? 🟢

<details>
<summary>👀 Answer देखें</summary>

HTTPS TLS से **encrypted** HTTP है। आपके और server के बीच कोई भी plain HTTP traffic पढ़ और बदल सकता है, API keys समेत। Real APIs के लिए हमेशा HTTPS use करें (`http://` सिर्फ़ `127.0.0.1` जैसे local servers के लिए ठीक है)।

</details>

---

## 🌍 Real-world scenario questions

### 17. Internal API call करते समय आपकी script कभी-कभी घंटों अटक जाती है। सबसे likely वजह और fix क्या है? 🟢

<details>
<summary>👀 Answer देखें</summary>

Timeout नहीं है। हर call में `timeout=(3, 30)` (या ऐसा ही कुछ) add करें, और `requests.Timeout` handle करें।

</details>

### 18. Batch job के दौरान AI API `429` return करती है। इसे कैसे handle करेंगे? 🟡

<details>
<summary>👀 Answer देखें</summary>

`Retry-After` पढ़ें (अगर है) और उतना wait करें; नहीं तो jitter के साथ exponential backoff use करें। Attempts की limit रखें, failures log करें और अगले item के साथ continue करें। Long-term में: request rate कम करें, requests को batch करें, या ज़्यादा quota माँगें।

</details>

### 19. आपका code `response.json()["name"]` करता है और `KeyError` के साथ crash हो जाता है, लेकिन URL सही लगता है। आप क्या check करेंगे? 🟡

<details>
<summary>👀 Answer देखें</summary>

**Status code**। `404` या `401` अक्सर error JSON (या `{}`) return करते हैं, जिसमें आपके expected fields नहीं होते। Body पढ़ने से पहले `raise_for_status()` call करें, और कुछ गलत लगे तो `response.status_code` और `response.text` log करें।

</details>

### 20. Python से Slack channel में deployment alert कैसे भेजेंगे? 🟡

<details>
<summary>👀 Answer देखें</summary>

Slack में incoming webhook बनाएँ (यह आपको एक secret URL देता है), URL को environment variable में रखें, फिर:
```python
requests.post(os.environ["SLACK_WEBHOOK_URL"], json={"text": "Deploy of payments-api failed"}, timeout=10).raise_for_status()
```

</details>

### 21. AI provider का SDK use करें या `requests` से सीधे उसकी HTTP API call करें? 🔴

<details>
<summary>👀 Answer देखें</summary>

आम तौर पर **SDK**: यह authentication (जैसे Bedrock के लिए AWS request signing), retries, timeouts, streaming और pagination handle करता है, और typed responses देता है। सीधे HTTP call करना सीखने, debugging, unsupported languages, या बहुत simple cases के लिए useful है। और यह जानना कि नीचे क्या होता है, SDK errors को समझना बहुत easy बना देता है।

</details>
