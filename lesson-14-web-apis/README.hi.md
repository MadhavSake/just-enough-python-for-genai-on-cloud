# Lesson 14 — `requests` के साथ Web APIs

🌐 [English](README.md) | **हिंदी**

🎯 **Interview prep:** इस lesson के [Interview questions और answers](interview-questions.hi.md)

**API** (Application Programming Interface) वह तरीका है जिससे programs internet पर एक-दूसरे से बात करते हैं। जब आप Amazon Bedrock, Vertex AI या OpenAI को call करते हैं, जब boto3 आपके servers list करता है, जब कोई dashboard cloud costs पढ़ता है, यह सब API को भेजी गई **HTTP requests** हैं, जिनमें JSON जाता है और JSON वापस आता है।

इस lesson में आप `requests` library से ये requests खुद भेजना सीखेंगे, और real life में गलत होने वाली हर चीज़ handle करना भी: errors, timeouts, rate limits और API keys। Real AI model call करने से पहले यह आख़िरी piece है।

| # | Topic | File |
|---|---|---|
| 1 | आपकी पहली API request | [`01_first_request.py`](01_first_request.py) |
| 2 | Query parameters और headers | [`02_params_and_headers.py`](02_params_and_headers.py) |
| 3 | Status codes और `raise_for_status()` | [`03_status_codes.py`](03_status_codes.py) |
| 4 | POST से data भेजना | [`04_sending_data.py`](04_sending_data.py) |
| 5 | Timeouts और retries | [`05_timeouts_and_retries.py`](05_timeouts_and_retries.py) |
| 6 | API keys, Bearer tokens और Sessions | [`06_api_keys.py`](06_api_keys.py) |
| 7 | Real-world example: एक robust AI API client | [`07_real_world_example.py`](07_real_world_example.py) + [`mock_ai_server.py`](mock_ai_server.py) |

### ⚙️ Setup
```powershell
python -m pip install requests      # अपने venv के अंदर (Lesson 13)
python lesson-14-web-apis\01_first_request.py
```

**इस lesson में use होने वाली APIs**, सब free, कोई account नहीं चाहिए:

| API | यह क्या है |
|---|---|
| [JSONPlaceholder](https://jsonplaceholder.typicode.com) | users, posts और todos वाली एक fake REST API, practice के लिए |
| [httpbin.org](https://httpbin.org) | आप जो भेजते हैं वह वापस echo करती है, और कोई भी status code या delay return कर सकती है, सीखने के लिए perfect |
| [`mock_ai_server.py`](mock_ai_server.py) | **आपके अपने computer पर चलने वाली fake AI API**: key माँगती है, JSON return करती है, और कभी-कभी "too many requests" कहती है, बिल्कुल real API की तरह। न internet, न खर्च। |

Parts 1–6 के लिए internet connection चाहिए। Part 7 पूरी तरह offline चलता है।

---

## HTTP कैसे काम करता है (2 minute में)

हर API call आपकी तरफ़ से एक **request** और server की तरफ़ से एक **response** है:

```
REQUEST                                          RESPONSE
POST https://api.example.com/v1/chat     →       201 Created
Authorization: Bearer sk-...                     Content-Type: application/json
Content-Type: application/json
                                                 {"output": {"text": "..."}}
{"messages": [{"role": "user", ...}]}
```

| Part | Meaning |
|---|---|
| **Method** | आप क्या चाहते हैं: `GET` (read), `POST` (create / process), `PUT` (replace), `DELETE` (remove) |
| **URL** | कहाँ: `https://host/path?key=value` |
| **Headers** | extra information: आप कौन हैं (API key), किस format में भेज रहे हैं |
| **Body** | आप जो data भेजते हैं (आम तौर पर JSON), `GET` के साथ use नहीं होता |
| **Status code** | क्या हुआ: `200` OK, `404` not found, `429` too many requests, `500` server error |

---

## 1. आपकी पहली API request

▶️ Code: [`01_first_request.py`](01_first_request.py) · Run: `python lesson-14-web-apis\01_first_request.py`

```python
import requests

response = requests.get("https://jsonplaceholder.typicode.com/todos/1", timeout=10)

response.status_code     # 200
response.ok              # 400 से नीचे के हर code के लिए True
response.headers         # response headers का dict जैसा object
response.text            # body, text की तरह
response.json()          # body को Python dict में बदल देता है, एक step में!
```

```
Status code : 200
OK?         : True
Content type: application/json; charset=utf-8
As a dict   : {'userId': 1, 'id': 1, 'title': 'delectus aut autem', 'completed': False}
```

💡 `response.json()` आपके लिए `json.loads(response.text)` करता है (Lesson 11)।

💡 **हमेशा `timeout=` pass करें**, क्यों, यह आप Part 5 में देखेंगे।

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** monitoring API से server का status पढ़ना; check करना कि आपकी app का `/health` endpoint answer देता है
- **GenAI:** हर AI SDK (Bedrock, Vertex, OpenAI) अंदर से बिल्कुल यही करता है

---

## 2. Query parameters और headers

▶️ Code: [`02_params_and_headers.py`](02_params_and_headers.py) · Run: `python lesson-14-web-apis\02_params_and_headers.py`

**Query parameters** URL में `?` के बाद add होने वाले filters हैं। इन्हें `params=` के साथ dict की तरह दें, और `requests` URL बना देता है, spaces और symbols को सही तरीके से encode करके:

```python
requests.get("https://jsonplaceholder.typicode.com/posts", params={"userId": 2}, timeout=10)
# → https://jsonplaceholder.typicode.com/posts?userId=2
```

**Headers** request के साथ extra information ले जाते हैं:

```python
requests.get(url, headers={"User-Agent": "cost-checker/1.0", "X-Team": "platform"}, timeout=10)
```

`httpbin.org/get` जो कुछ भी receive करता है वह वापस भेज देता है, ताकि आप exactly देख सकें कि क्या गया:
```
URL sent    : https://httpbin.org/get?region=ap-south-1&env=prod+env
Params seen : {'env': 'prod env', 'region': 'ap-south-1'}
User-Agent  : cost-checker/1.0
```
ध्यान दें कि `"prod env"` का space URL में `+` बन गया। यह `params=` ने आपके लिए किया।

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** results filter करना: `params={"region": "ap-south-1", "status": "running"}`; लंबी lists को pages में पढ़ना: `params={"page": 2, "per_page": 100}`
- **GenAI:** headers आपकी API key और API version (`anthropic-version`, `api-version`...) ले जाते हैं

---

## 3. Status codes और `raise_for_status()`

▶️ Code: [`03_status_codes.py`](03_status_codes.py) · Run: `python lesson-14-web-apis\03_status_codes.py`

| Code | Name | मतलब | Retry? |
|---|---|---|---|
| `200` | OK | काम हो गया | — |
| `201` | Created | कुछ create हुआ | — |
| `400` | Bad Request | आपकी request गलत है (bad JSON, missing field) | ❌ अपना code fix करें |
| `401` | Unauthorized | API key missing या गलत है | ❌ key fix करें |
| `403` | Forbidden | key काम करती है लेकिन यह करने की permission नहीं | ❌ permissions fix करें |
| `404` | Not Found | वह चीज़ exist नहीं करती | ❌ |
| `429` | Too Many Requests | आप बहुत fast भेज रहे हैं (**rate limit**) | ✅ wait करके retry |
| `500` | Internal Server Error | server crash हो गया | ✅ शायद |
| `502` / `503` / `504` | Bad Gateway / Unavailable / Timeout | service थोड़ी देर के लिए down है | ✅ retry |

**Rule of thumb:** `2xx` = success · `4xx` = **आपकी** गलती · `5xx` = **उनकी** problem।

⚠️ **`requests` 404 या 500 पर खुद error raise नहीं करता**, response में बस वह status code होता है। किसी भी `4xx`/`5xx` को `requests.HTTPError` में बदलने के लिए `raise_for_status()` call करें:

```python
try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    print(response.json()["name"])
except requests.HTTPError as error:
    print("HTTP error:", error.response.status_code)
```

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** uptime checkers `2xx` को UP और बाकी सबको DOWN report करते हैं; deployment scripts `4xx` पर रुक जाती हैं
- **GenAI:** `401` → गलत key, `429` → धीरे भेजो, `400` → आपका prompt या settings invalid हैं (जैसे बहुत ज़्यादा tokens)

---

## 4. POST से data भेजना

▶️ Code: [`04_sending_data.py`](04_sending_data.py) · Run: `python lesson-14-web-apis\04_sending_data.py`

```python
new_post = {"title": "Disk alert", "body": "web-1 disk is 92% full", "userId": 1}
response = requests.post("https://jsonplaceholder.typicode.com/posts", json=new_post, timeout=10)
response.status_code        # 201
response.json()             # {..., 'id': 101}
```

**`json=`** दो काम करता है: आपकी dict को JSON text में बदलता है, **और** header `Content-Type: application/json` set करता है। लगभग हर modern API (AI APIs समेत) यही expect करती है।

| Method | Use | Example |
|---|---|---|
| `requests.get(url)` | read | servers list करना |
| `requests.post(url, json=...)` | create / process | AI को prompt भेजना |
| `requests.put(url, json=...)` | replace | config update करना |
| `requests.delete(url)` | remove | पुराना snapshot delete करना |

💡 JSONPlaceholder आपका data save करने का सिर्फ़ **दिखावा** करती है, यह practice API है।

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** Slack या Microsoft Teams को alert भेजना (दोनों webhook URL पर JSON वाला `POST` accept करते हैं); API से CI pipeline trigger करना
- **GenAI:** **हर AI request JSON वाला एक `POST` है**: `{"model": "...", "messages": [...]}`

---

## 5. Timeouts और retries

▶️ Code: [`05_timeouts_and_retries.py`](05_timeouts_and_retries.py) · Run: `python lesson-14-web-apis\05_timeouts_and_retries.py`

⚠️ **Default में `requests` हमेशा wait करता रहता है।** Server अटक जाए तो आपकी script भी अटक जाती है, शायद किसी scheduled job के अंदर घंटों तक। **हमेशा** timeout set करें:

```python
requests.get(url, timeout=10)          # 10 seconds बाद हार मान लो
requests.get(url, timeout=(3, 30))     # connect के लिए 3 s, answer के wait के लिए 30 s
```

`(connect, read)` AI calls के लिए useful है: connect जल्दी होना चाहिए, लेकिन लंबा answer generate होने में time लग सकता है।

**Network exceptions** (सब `requests` के अंदर):

| Exception | कब |
|---|---|
| `requests.Timeout` | time पर कोई answer नहीं |
| `requests.ConnectionError` | server तक नहीं पहुँच पाए (गलत address, internet नहीं, server down) |
| `requests.HTTPError` | `4xx`/`5xx` पर `raise_for_status()` से |
| `requests.RequestException` | ऊपर सबका parent, कोई भी `requests` error catch करता है |

जो अपने आप ठीक हो सकता है उसे **retry** करें (Lesson 12): timeouts, connection errors, और status codes `429`, `500`, `502`, `503`, `504`:

```
Calling a URL that always returns 503:
  attempt 1: status 503, retrying in 0.5s
  attempt 2: status 503, retrying in 1.0s
  -> gave up after 3 attempts (status 503)
```

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** scripts और Lambdas में health checks और API calls में हमेशा timeouts होते हैं, एक अटकी हुई call पूरा deployment रोक सकती है
- **GenAI:** per minute बहुत ज़्यादा requests भेजने पर AI APIs `429` return करती हैं, और overloaded होने पर `5xx`। Backoff के साथ retries ज़रूरी हैं

---

## 6. API keys, Bearer tokens और Sessions

▶️ Code: [`06_api_keys.py`](06_api_keys.py) · Run: `python lesson-14-web-apis\06_api_keys.py`

ज़्यादातर APIs को एक **key** चाहिए, ताकि उन्हें पता रहे कि कौन call कर रहा है (और bill किसे भेजना है)। इसे भेजने का सबसे common तरीका है **`Bearer <key>`** वाला `Authorization` header:

```python
import os
api_key = os.getenv("DEMO_API_KEY")                 # environment / .env से, code में कभी नहीं
headers = {"Authorization": f"Bearer {api_key}"}
requests.get("https://httpbin.org/bearer", headers=headers, timeout=10)    # 200
requests.get("https://httpbin.org/bearer", timeout=10)                     # 401 Unauthorized
```

(कुछ APIs अलग header name use करती हैं, जैसे `x-api-key: <key>`, उनका documentation बताता है कि कौन सा।)

**`Session`** हर call के लिए headers याद रखता है और **connection reuse** करता है, जिससे बहुत सारी requests भेजते समय यह fast होता है:

```python
session = requests.Session()
session.headers.update({"Authorization": f"Bearer {api_key}"})
session.get(url, timeout=10)       # header अपने आप भेजा जाता है
```

🔐 Full key कभी print या log न करें: `api_key[-4:]` सिर्फ़ last 4 characters दिखाता है।

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** GitHub, Datadog, PagerDuty, Slack... के API tokens
- **GenAI:** OpenAI-style APIs `Authorization: Bearer ...` use करती हैं; दूसरी `x-api-key` जैसे headers। (ज़्यादातर AWS services एक अलग, ज़्यादा secure तरीका use करती हैं: हर request आपके AWS credentials से **sign** होती है। Lesson 17 से boto3 यह आपके लिए करता है।)

---

## 7. Real-world example: एक robust AI API client

▶️ Code: [`07_real_world_example.py`](07_real_world_example.py) · Run: `python lesson-14-web-apis\07_real_world_example.py`

यह [`mock_ai_server.py`](mock_ai_server.py) के against **सब कुछ** एक साथ लाता है। यह आपके अपने computer पर चलने वाली एक fake AI API है जो real API की तरह behave करती है (key माँगती है, JSON return करती है, और हर 3rd request को `429` + `Retry-After` header के साथ reject करती है)। Script इसे अपने आप start कर देती है, इसलिए दूसरे terminal की ज़रूरत नहीं।

| Feature | कैसे |
|---|---|
| Header में API key, एक बार set | `Session` + `Authorization: Bearer ...` |
| AI chat format में request | `post(..., json={"model": ..., "messages": [...]})` |
| कभी न अटकना | `timeout=(3, 10)` |
| Rate limit → server जितना कहे उतना wait, फिर retry | `status_code == 429` + `Retry-After` header |
| गलत key → साफ़ message के साथ रुकना (retry नहीं) | `status_code == 401` → `AIError` |
| कोई और error → raise | `raise_for_status()` |
| Tokens (= cost) count करना | `result["usage"]` |

```
Health check: {'status': 'ok'}
Q: Why does my pod keep restarting?
    A: The pod is probably out of memory. Check it with: kubectl describe pod.
Q: Why is CPU so high?
    A: High CPU usually means more traffic. Add replicas or a larger instance.
Q: How can I reduce cloud cost?
    429 rate limit, waiting 1s (attempt 1)
    A: Stop idle dev servers at night and use smaller instance types.
Q: Why is the disk full?
    A: The disk is full of old logs. Set up log rotation.

Tokens used: 62 in / 47 out
With a wrong key: API key rejected - check AI_API_KEY
```

💡 `mock_ai_server.py` अंदर से कैसे काम करता है, यह समझने की ज़रूरत नहीं। आप इसे अकेले भी run कर सकते हैं: `python lesson-14-web-apis\mock_ai_server.py`, और जब तक यह चल रहा है तब तक दूसरे terminal से इसे call कर सकते हैं।

💡 Lesson 22 में आप Amazon Bedrock पर एक **real** model call करेंगे। Structure same रहता है: messages बनाओ, भेजो, errors handle करो, answer और token usage पढ़ो।

---

## ⚠️ Common mistakes

### 1. Timeout नहीं 🔴 (कोई error नहीं, program बस अटक जाता है!)
```python
❌ requests.get(url)
```
```python
✅ requests.get(url, timeout=10)
```

### 2. Status code check न करना 🔴 (कोई error नहीं, empty data!)
```python
❌ user = requests.get("https://jsonplaceholder.typicode.com/users/9999", timeout=10).json()
print(user)      # {}, 404 पर किसी का ध्यान नहीं गया; user["name"] बाद में KeyError के साथ crash होगा
```
```python
✅ response = requests.get(url, timeout=10)
response.raise_for_status()
user = response.json()
```

### 3. ऐसे response पर `.json()` call करना जो JSON नहीं है
```python
❌ requests.get("https://httpbin.org/html", timeout=10).json()
```
```
requests.exceptions.JSONDecodeError: Expecting value: line 1 column 1 (char 0)
```
✅ `response.headers["Content-Type"]` check करें, या `requests.JSONDecodeError` catch करें। यह अक्सर तब होता है जब expected JSON की जगह कोई error page (HTML) वापस आता है।

### 4. `https://` भूल जाना
```python
❌ requests.get("jsonplaceholder.typicode.com/todos/1")
```
```
requests.exceptions.MissingSchema: Invalid URL 'jsonplaceholder.typicode.com/todos/1': No scheme supplied. Perhaps you meant https://jsonplaceholder.typicode.com/todos/1?
```

### 5. Server चल नहीं रहा (या address गलत है)
```python
❌ requests.get("http://127.0.0.1:8765/health", timeout=3)     # mock server start नहीं हुआ
```
```
requests.exceptions.ConnectionError: HTTPConnectionPool(host='127.0.0.1', port=8765): Max retries exceeded with url: /health (Caused by NewConnectionError(...))
```
✅ URL check करें और देखें कि service up है। यहाँ "Max retries exceeded" का मतलब बस इतना है: *"मैं connect नहीं कर पाया"*।

### 6. Brackets के बिना `.json` 🔴 (कोई error नहीं, गलत value!)
```python
❌ data = response.json
print(data)      # <bound method Response.json of <Response [200]>>
```
```python
✅ data = response.json()
```

### 7. `json=` की जगह `data=` 🔴 (कोई error नहीं, लेकिन API को गलत format मिलता है!)
```python
❌ requests.post(url, data={"q": "cpu"})       # web form की तरह गया: application/x-www-form-urlencoded
```
```python
✅ requests.post(url, json={"q": "cpu"})       # JSON की तरह गया: application/json
```
JSON expect करने वाली API `400 Bad Request` देगी या आपका data ignore कर देगी।

### 8. URLs हाथ से बनाना
```python
❌ requests.get(f"https://api.example.com/search?q={query}")     # spaces, &, # ... पर टूट जाता है
```
```python
✅ requests.get("https://api.example.com/search", params={"q": query}, timeout=10)
```

### 9. सब कुछ retry करना 🔴 (time और पैसा बर्बाद!)
❌ `400`, `401`, `403` या `404` को retry करना, ये हर बार fail होंगे। Paid AI APIs में failed retries भी आपकी limits में count हो सकती हैं।
✅ सिर्फ़ timeouts, connection errors और `429`/`5xx` retry करें। Server `Retry-After` header भेजे तो उसका पालन करें।

### 10. Code में API keys
❌ `headers = {"Authorization": "Bearer sk-live-abc123..."}` git में commit हो गया।
✅ `os.getenv("AI_API_KEY")`, और key `.env` में (Lesson 13)।

---

## Quick recap

| Concept | Example |
|---|---|
| GET | `requests.get(url, timeout=10)` |
| Query params | `params={"userId": 2}` |
| Headers | `headers={"User-Agent": "my-app/1.0"}` |
| POST JSON | `requests.post(url, json=data, timeout=10)` |
| Status | `r.status_code`, `r.ok`, `r.reason` |
| 4xx/5xx पर fail | `r.raise_for_status()` |
| Body | `r.json()`, `r.text` |
| Timeout | `timeout=10` या `timeout=(3, 30)` |
| Errors | `requests.Timeout`, `ConnectionError`, `HTTPError`, `RequestException` |
| API key | `headers={"Authorization": f"Bearer {key}"}` |
| Session | `s = requests.Session(); s.headers.update({...})` |
| Rate limit | `429` → `Retry-After` seconds wait → retry |

---

## 🏋️ Exercises

हर file `lesson-14-web-apis` folder के अंदर बनाएँ और run करें। पहले खुद try करें, फिर solution check करें। (Exercises 1–4 के लिए internet चाहिए।)

### Exercise 1 — एक user लाना 🟢 Easy
`ex1_get_user.py` बनाएँ। `https://jsonplaceholder.typicode.com/users/1` को GET करें, status check करें, और print करें:
```
Name    : Leanne Graham
Email   : Sincere@april.biz
City    : Gwenborough
Company : Romaguera-Crona
Status  : 200 in 0.31s
```
💡 City और company **nested** हैं (Lesson 11)। `response.elapsed.total_seconds()` time देता है, आपका time अलग होगा।

✅ Solution: [`solutions/ex1_get_user.py`](solutions/ex1_get_user.py)

### Exercise 2 — URL status checker 🟢 Easy
`ex2_status_checker.py` बनाएँ जिसमें `check(url)` function हो, जो `UP (200)`, `CLIENT ERROR (404)`, `SERVER ERROR (500)`, `TIMEOUT` या `CANNOT CONNECT` return करे। `timeout=2` use करें। ये URLs check करें और count करें कि कितने up हैं:
```python
URLS = [
    "https://jsonplaceholder.typicode.com/posts/1",
    "https://jsonplaceholder.typicode.com/posts/99999",
    "https://httpbin.org/status/500",
    "https://httpbin.org/delay/3",
    "http://127.0.0.1:9/",
]
```
```
UP (200)           https://jsonplaceholder.typicode.com/posts/1
CLIENT ERROR (404) https://jsonplaceholder.typicode.com/posts/99999
SERVER ERROR (500) https://httpbin.org/status/500
TIMEOUT            https://httpbin.org/delay/3
CANNOT CONNECT     http://127.0.0.1:9/
1/5 up
```
✅ Solution: [`solutions/ex2_status_checker.py`](solutions/ex2_status_checker.py)

### Exercise 3 — Todo report 🟡 Medium
`ex3_todo_report.py` बनाएँ। सिर्फ़ user 1 के todos पाने के लिए **`params=` के साथ** `https://jsonplaceholder.typicode.com/todos` को GET करें, फिर print करें:
```
User 1: 20 todos
Done    : 11 (55%)
Pending : 9
First 3 pending:
  - #1 delectus aut autem
  - #2 quis ut nam facilis et officia qui
  - #3 fugiat veniam minus
```
✅ Solution: [`solutions/ex3_todo_report.py`](solutions/ex3_todo_report.py)

### Exercise 4 — Post बनाकर inspect करना 🟡 Medium
`ex4_create_post.py` बनाएँ। JSONPlaceholder को `{"title": "Weekly cost report", "body": "Total: $325.87", "userId": 3}` POST करें, check करें कि यह create हुआ, फिर same data को custom `User-Agent` के साथ `https://httpbin.org/post` पर POST करें और print करें कि server को क्या मिला:
```
201 Created -> new post id 101
Same title back: True
Content-Type : application/json
User-Agent   : cost-reporter/2.0
Body received: {'body': 'Total: $325.87', 'title': 'Weekly cost report', 'userId': 3}
```
✅ Solution: [`solutions/ex4_create_post.py`](solutions/ex4_create_post.py)

### Exercise 5 — Retries वाला AI client 🔴 Hard
`ex5_ai_client.py` बनाएँ जो **mock AI server** use करे (offline काम करता है)। `ask(question, api_key, attempts=3)` लिखें जो:
- Bearer key के साथ `/v1/chat` पर `{"model": "mock-small", "messages": [{"role": "user", "content": question}]}` POST करे
- `429` पर: `Retry-After` seconds wait करे और फिर try करे
- `401` पर: `PermissionError("invalid API key")` raise करे
- बाकी में: `raise_for_status()`, फिर `result["output"]["text"]` return करे

Key `demo-key` के साथ 4 questions पूछें, फिर एक `bad-key` के साथ:
```
Q: My pod restarts, why?
A: The pod is probably out of memory. Check it with: kubectl describe pod.
Q: CPU is at 95%
A: High CPU usually means more traffic. Add replicas or a larger instance.
Q: Tell me a joke
  (rate limited, retry 1 in 1s)
A: I don't know yet. Try asking about pods, CPU, disk or cost.
Q: How do I cut cost?
A: Stop idle dev servers at night and use smaller instance types.
Bad key -> invalid API key
```
💡 अपनी file **lesson folder में** रखें (`mock_ai_server.py` के बगल में), फिर बस `import mock_ai_server` करें और top पर `mock_ai_server.start_in_background()` call करें। (Solution एक folder और अंदर है, इसलिए वह पहले lesson folder को `sys.path` में add करता है, यानी उन folders की list जहाँ Python modules ढूँढता है, Lesson 13।)

✅ Solution: [`solutions/ex5_ai_client.py`](solutions/ex5_ai_client.py)

---

➡️ **Next:** Lesson 15 — Classes (OOP basics): boto3 जैसे SDKs के अंदर के objects को समझना
