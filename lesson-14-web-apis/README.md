# Lesson 14 — Web APIs with `requests`

🌐 **English** | [हिंदी](README.hi.md)

🎯 **Interview prep:** [Interview questions & answers](interview-questions.md) for this lesson

An **API** (Application Programming Interface) is how programs talk to each other over the internet. When you call Amazon Bedrock, Vertex AI, or OpenAI, when boto3 lists your servers, when a dashboard reads cloud costs — it's all **HTTP requests** to an API, with JSON going in and JSON coming back.

This lesson teaches you to make those requests yourself with the `requests` library — and to handle everything that goes wrong in real life: errors, timeouts, rate limits and API keys. It's the last piece you need before calling a real AI model.

| # | Topic | File |
|---|---|---|
| 1 | Your first API request | [`01_first_request.py`](01_first_request.py) |
| 2 | Query parameters and headers | [`02_params_and_headers.py`](02_params_and_headers.py) |
| 3 | Status codes and `raise_for_status()` | [`03_status_codes.py`](03_status_codes.py) |
| 4 | Sending data with POST | [`04_sending_data.py`](04_sending_data.py) |
| 5 | Timeouts and retries | [`05_timeouts_and_retries.py`](05_timeouts_and_retries.py) |
| 6 | API keys, Bearer tokens and Sessions | [`06_api_keys.py`](06_api_keys.py) |
| 7 | Real-world example: a robust AI API client | [`07_real_world_example.py`](07_real_world_example.py) + [`mock_ai_server.py`](mock_ai_server.py) |

### ⚙️ Setup
```powershell
python -m pip install requests      # inside your venv (Lesson 13)
python lesson-14-web-apis\01_first_request.py
```

**The APIs used in this lesson** — all free, no account needed:

| API | What it is |
|---|---|
| [JSONPlaceholder](https://jsonplaceholder.typicode.com) | a fake REST API with users, posts and todos — for practice |
| [httpbin.org](https://httpbin.org) | echoes back whatever you send, and can return any status code or delay — perfect for learning |
| [`mock_ai_server.py`](mock_ai_server.py) | a **fake AI API that runs on your own computer** — needs a key, returns JSON, and sometimes says "too many requests", just like a real one. No internet, no cost. |

Parts 1–6 need an internet connection. Part 7 runs fully offline.

---

## How HTTP works (2-minute version)

Every API call is a **request** from you and a **response** from the server:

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
| **Method** | what you want: `GET` (read), `POST` (create / process), `PUT` (replace), `DELETE` (remove) |
| **URL** | where: `https://host/path?key=value` |
| **Headers** | extra information: who you are (API key), what format you send |
| **Body** | the data you send (usually JSON) — not used with `GET` |
| **Status code** | how it went: `200` OK, `404` not found, `429` too many requests, `500` server error |

---

## 1. Your first API request

▶️ Code: [`01_first_request.py`](01_first_request.py) · Run: `python lesson-14-web-apis\01_first_request.py`

```python
import requests

response = requests.get("https://jsonplaceholder.typicode.com/todos/1", timeout=10)

response.status_code     # 200
response.ok              # True for any code below 400
response.headers         # a dict-like object of response headers
response.text            # the body as text
response.json()          # the body turned into a Python dict — in one step!
```

```
Status code : 200
OK?         : True
Content type: application/json; charset=utf-8
As a dict   : {'userId': 1, 'id': 1, 'title': 'delectus aut autem', 'completed': False}
```

💡 `response.json()` does `json.loads(response.text)` for you (Lesson 11).

💡 **Always pass `timeout=`** — you'll see why in Part 5.

### 🌍 Where is this used in real projects?
- **Cloud:** read a server's status from a monitoring API; check that your app's `/health` endpoint answers
- **GenAI:** every AI SDK (Bedrock, Vertex, OpenAI) does exactly this under the hood

---

## 2. Query parameters and headers

▶️ Code: [`02_params_and_headers.py`](02_params_and_headers.py) · Run: `python lesson-14-web-apis\02_params_and_headers.py`

**Query parameters** are filters added to the URL after `?`. Give them as a dict with `params=` and `requests` builds the URL — correctly encoding spaces and symbols:

```python
requests.get("https://jsonplaceholder.typicode.com/posts", params={"userId": 2}, timeout=10)
# → https://jsonplaceholder.typicode.com/posts?userId=2
```

**Headers** carry extra information with the request:

```python
requests.get(url, headers={"User-Agent": "cost-checker/1.0", "X-Team": "platform"}, timeout=10)
```

`httpbin.org/get` sends back everything it received, so you can see exactly what went out:
```
URL sent    : https://httpbin.org/get?region=ap-south-1&env=prod+env
Params seen : {'env': 'prod env', 'region': 'ap-south-1'}
User-Agent  : cost-checker/1.0
```
Notice the space in `"prod env"` became `+` in the URL — `params=` did that for you.

### 🌍 Where is this used in real projects?
- **Cloud:** filter results — `params={"region": "ap-south-1", "status": "running"}`; page through long lists — `params={"page": 2, "per_page": 100}`
- **GenAI:** headers carry your API key and the API version (`anthropic-version`, `api-version`...)

---

## 3. Status codes and `raise_for_status()`

▶️ Code: [`03_status_codes.py`](03_status_codes.py) · Run: `python lesson-14-web-apis\03_status_codes.py`

| Code | Name | Means | Retry? |
|---|---|---|---|
| `200` | OK | it worked | — |
| `201` | Created | something was created | — |
| `400` | Bad Request | your request is wrong (bad JSON, missing field) | ❌ fix your code |
| `401` | Unauthorized | missing or wrong API key | ❌ fix the key |
| `403` | Forbidden | the key works but isn't allowed to do this | ❌ fix permissions |
| `404` | Not Found | that thing doesn't exist | ❌ |
| `429` | Too Many Requests | you're sending too fast (**rate limit**) | ✅ wait and retry |
| `500` | Internal Server Error | the server crashed | ✅ maybe |
| `502` / `503` / `504` | Bad Gateway / Unavailable / Timeout | the service is temporarily down | ✅ retry |

**Rule of thumb:** `2xx` = success · `4xx` = **your** mistake · `5xx` = **their** problem.

⚠️ **`requests` does NOT raise an error for 404 or 500 by itself** — the response just has that status code. Call `raise_for_status()` to turn any `4xx`/`5xx` into a `requests.HTTPError`:

```python
try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    print(response.json()["name"])
except requests.HTTPError as error:
    print("HTTP error:", error.response.status_code)
```

### 🌍 Where is this used in real projects?
- **Cloud:** uptime checkers report `2xx` as UP and everything else as DOWN; deployment scripts stop on `4xx`
- **GenAI:** `401` → wrong key, `429` → slow down, `400` → your prompt or settings are invalid (e.g. too many tokens)

---

## 4. Sending data with POST

▶️ Code: [`04_sending_data.py`](04_sending_data.py) · Run: `python lesson-14-web-apis\04_sending_data.py`

```python
new_post = {"title": "Disk alert", "body": "web-1 disk is 92% full", "userId": 1}
response = requests.post("https://jsonplaceholder.typicode.com/posts", json=new_post, timeout=10)
response.status_code        # 201
response.json()             # {..., 'id': 101}
```

**`json=`** does two things: turns your dict into JSON text, **and** sets the header `Content-Type: application/json`. That's what almost every modern API (including AI APIs) expects.

| Method | Use | Example |
|---|---|---|
| `requests.get(url)` | read | list servers |
| `requests.post(url, json=...)` | create / process | send a prompt to an AI |
| `requests.put(url, json=...)` | replace | update a config |
| `requests.delete(url)` | remove | delete an old snapshot |

💡 JSONPlaceholder only **pretends** to save your data — it's a practice API.

### 🌍 Where is this used in real projects?
- **Cloud:** send an alert to Slack or Microsoft Teams (both accept a `POST` with JSON to a webhook URL); trigger a CI pipeline through its API
- **GenAI:** **every AI request is a `POST`** with JSON: `{"model": "...", "messages": [...]}`

---

## 5. Timeouts and retries

▶️ Code: [`05_timeouts_and_retries.py`](05_timeouts_and_retries.py) · Run: `python lesson-14-web-apis\05_timeouts_and_retries.py`

⚠️ **By default, `requests` waits forever.** If a server hangs, your script hangs too — maybe for hours inside a scheduled job. **Always** set a timeout:

```python
requests.get(url, timeout=10)          # give up after 10 seconds
requests.get(url, timeout=(3, 30))     # 3 s to connect, 30 s to wait for the answer
```

`(connect, read)` is useful for AI calls: connecting should be quick, but a long answer can take a while to generate.

**The network exceptions** (all inside `requests`):

| Exception | When |
|---|---|
| `requests.Timeout` | no answer in time |
| `requests.ConnectionError` | can't reach the server (wrong address, no internet, server down) |
| `requests.HTTPError` | from `raise_for_status()` on a `4xx`/`5xx` |
| `requests.RequestException` | the parent of all of the above — catches any `requests` error |

**Retry** what can fix itself (Lesson 12): timeouts, connection errors, and the status codes `429`, `500`, `502`, `503`, `504`:

```
Calling a URL that always returns 503:
  attempt 1: status 503, retrying in 0.5s
  attempt 2: status 503, retrying in 1.0s
  -> gave up after 3 attempts (status 503)
```

### 🌍 Where is this used in real projects?
- **Cloud:** health checks and API calls in scripts and Lambdas always have timeouts — a hung call can block a whole deployment
- **GenAI:** AI APIs return `429` when you send too many requests per minute, and `5xx` when they're overloaded — retries with backoff are mandatory

---

## 6. API keys, Bearer tokens and Sessions

▶️ Code: [`06_api_keys.py`](06_api_keys.py) · Run: `python lesson-14-web-apis\06_api_keys.py`

Most APIs need a **key** so they know who is calling (and who to bill). The most common way to send it is an `Authorization` header with **`Bearer <key>`**:

```python
import os
api_key = os.getenv("DEMO_API_KEY")                 # from the environment / .env — never in code
headers = {"Authorization": f"Bearer {api_key}"}
requests.get("https://httpbin.org/bearer", headers=headers, timeout=10)    # 200
requests.get("https://httpbin.org/bearer", timeout=10)                     # 401 Unauthorized
```

(Some APIs use a different header name, like `x-api-key: <key>` — their documentation tells you which.)

A **`Session`** remembers headers for every call and **reuses the connection**, which is faster when you make many requests:

```python
session = requests.Session()
session.headers.update({"Authorization": f"Bearer {api_key}"})
session.get(url, timeout=10)       # the header is sent automatically
```

🔐 Never print or log a full key: `api_key[-4:]` shows only the last 4 characters.

### 🌍 Where is this used in real projects?
- **Cloud:** API tokens for GitHub, Datadog, PagerDuty, Slack...
- **GenAI:** OpenAI-style APIs use `Authorization: Bearer ...`; others use headers like `x-api-key`. (Most AWS services use a different, more secure method — every request is **signed** with your AWS credentials. boto3 does that for you, from Lesson 17.)

---

## 7. Real-world example: a robust AI API client

▶️ Code: [`07_real_world_example.py`](07_real_world_example.py) · Run: `python lesson-14-web-apis\07_real_world_example.py`

This brings **everything** together, against [`mock_ai_server.py`](mock_ai_server.py) — a fake AI API on your own computer that behaves like a real one (needs a key, returns JSON, and rejects every 3rd request with `429` + a `Retry-After` header). The script starts it automatically, so you don't need a second terminal.

| Feature | How |
|---|---|
| API key in a header, set once | `Session` + `Authorization: Bearer ...` |
| Request in the AI chat format | `post(..., json={"model": ..., "messages": [...]})` |
| Never hang | `timeout=(3, 10)` |
| Rate limit → wait the time the server asks for, then retry | `status_code == 429` + `Retry-After` header |
| Wrong key → stop with a clear message (don't retry) | `status_code == 401` → `AIError` |
| Any other error → raise | `raise_for_status()` |
| Count tokens (= cost) | `result["usage"]` |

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

💡 You don't need to understand how `mock_ai_server.py` works inside. You can also run it on its own — `python lesson-14-web-apis\mock_ai_server.py` — and call it from another terminal while it runs.

💡 In Lesson 22 you'll call a **real** model on Amazon Bedrock. The structure stays the same — build messages, send, handle errors, read the answer and token usage.

---

## ⚠️ Common mistakes

### 1. No timeout 🔴 (no error — the program just hangs!)
```python
❌ requests.get(url)
```
```python
✅ requests.get(url, timeout=10)
```

### 2. Not checking the status code 🔴 (no error, empty data!)
```python
❌ user = requests.get("https://jsonplaceholder.typicode.com/users/9999", timeout=10).json()
print(user)      # {}  — the 404 went unnoticed; user["name"] crashes later with KeyError
```
```python
✅ response = requests.get(url, timeout=10)
response.raise_for_status()
user = response.json()
```

### 3. Calling `.json()` on a response that isn't JSON
```python
❌ requests.get("https://httpbin.org/html", timeout=10).json()
```
```
requests.exceptions.JSONDecodeError: Expecting value: line 1 column 1 (char 0)
```
✅ Check `response.headers["Content-Type"]`, or catch `requests.JSONDecodeError`. This often happens when an error page (HTML) comes back instead of the JSON you expected.

### 4. Forgetting `https://`
```python
❌ requests.get("jsonplaceholder.typicode.com/todos/1")
```
```
requests.exceptions.MissingSchema: Invalid URL 'jsonplaceholder.typicode.com/todos/1': No scheme supplied. Perhaps you meant https://jsonplaceholder.typicode.com/todos/1?
```

### 5. The server isn't running (or the address is wrong)
```python
❌ requests.get("http://127.0.0.1:8765/health", timeout=3)     # mock server not started
```
```
requests.exceptions.ConnectionError: HTTPConnectionPool(host='127.0.0.1', port=8765): Max retries exceeded with url: /health (Caused by NewConnectionError(...))
```
✅ Check the URL and that the service is up. "Max retries exceeded" here just means *"I couldn't connect"*.

### 6. `.json` without brackets 🔴 (no error, wrong value!)
```python
❌ data = response.json
print(data)      # <bound method Response.json of <Response [200]>>
```
```python
✅ data = response.json()
```

### 7. `data=` instead of `json=` 🔴 (no error, but the API gets the wrong format!)
```python
❌ requests.post(url, data={"q": "cpu"})       # sent as a web form: application/x-www-form-urlencoded
```
```python
✅ requests.post(url, json={"q": "cpu"})       # sent as JSON: application/json
```
An API expecting JSON will answer `400 Bad Request` or ignore your data.

### 8. Building URLs by hand
```python
❌ requests.get(f"https://api.example.com/search?q={query}")     # breaks with spaces, &, # ...
```
```python
✅ requests.get("https://api.example.com/search", params={"q": query}, timeout=10)
```

### 9. Retrying everything 🔴 (wasted time and money!)
❌ Retrying `400`, `401`, `403` or `404` — they will fail every time. With paid AI APIs, failed retries can still count against your limits.
✅ Retry only timeouts, connection errors and `429`/`5xx`. Respect the `Retry-After` header when the server sends one.

### 10. API keys in code
❌ `headers = {"Authorization": "Bearer sk-live-abc123..."}` committed to git.
✅ `os.getenv("AI_API_KEY")` with the key in `.env` (Lesson 13).

---

## Quick recap

| Concept | Example |
|---|---|
| GET | `requests.get(url, timeout=10)` |
| Query params | `params={"userId": 2}` |
| Headers | `headers={"User-Agent": "my-app/1.0"}` |
| POST JSON | `requests.post(url, json=data, timeout=10)` |
| Status | `r.status_code`, `r.ok`, `r.reason` |
| Fail on 4xx/5xx | `r.raise_for_status()` |
| Body | `r.json()`, `r.text` |
| Timeout | `timeout=10` or `timeout=(3, 30)` |
| Errors | `requests.Timeout`, `ConnectionError`, `HTTPError`, `RequestException` |
| API key | `headers={"Authorization": f"Bearer {key}"}` |
| Session | `s = requests.Session(); s.headers.update({...})` |
| Rate limit | `429` → wait `Retry-After` seconds → retry |

---

## 🏋️ Exercises

Create each file inside the `lesson-14-web-apis` folder and run it. Try first, then check the solution. (Exercises 1–4 need internet.)

### Exercise 1 — Get a user 🟢 Easy
Create `ex1_get_user.py`. GET `https://jsonplaceholder.typicode.com/users/1`, check the status, and print:
```
Name    : Leanne Graham
Email   : Sincere@april.biz
City    : Gwenborough
Company : Romaguera-Crona
Status  : 200 in 0.31s
```
💡 The city and company are **nested** (Lesson 11). `response.elapsed.total_seconds()` gives the time — yours will differ.

✅ Solution: [`solutions/ex1_get_user.py`](solutions/ex1_get_user.py)

### Exercise 2 — URL status checker 🟢 Easy
Create `ex2_status_checker.py` with a function `check(url)` that returns `UP (200)`, `CLIENT ERROR (404)`, `SERVER ERROR (500)`, `TIMEOUT` or `CANNOT CONNECT`. Use `timeout=2`. Check these URLs and count how many are up:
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
Create `ex3_todo_report.py`. GET `https://jsonplaceholder.typicode.com/todos` **with `params=`** to get only user 1's todos, then print:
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

### Exercise 4 — Create a post and inspect it 🟡 Medium
Create `ex4_create_post.py`. POST `{"title": "Weekly cost report", "body": "Total: $325.87", "userId": 3}` to JSONPlaceholder, check it was created, then POST the same data to `https://httpbin.org/post` with a custom `User-Agent` and print what the server received:
```
201 Created -> new post id 101
Same title back: True
Content-Type : application/json
User-Agent   : cost-reporter/2.0
Body received: {'body': 'Total: $325.87', 'title': 'Weekly cost report', 'userId': 3}
```
✅ Solution: [`solutions/ex4_create_post.py`](solutions/ex4_create_post.py)

### Exercise 5 — An AI client with retries 🔴 Hard
Create `ex5_ai_client.py` that uses the **mock AI server** (works offline). Write `ask(question, api_key, attempts=3)` that:
- POSTs `{"model": "mock-small", "messages": [{"role": "user", "content": question}]}` to `/v1/chat` with a Bearer key
- on `429`: waits `Retry-After` seconds and tries again
- on `401`: raises `PermissionError("invalid API key")`
- otherwise: `raise_for_status()`, then returns `result["output"]["text"]`

Ask 4 questions with the key `demo-key`, then one with `bad-key`:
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
💡 Put your file **in the lesson folder** (next to `mock_ai_server.py`), then just `import mock_ai_server` and call `mock_ai_server.start_in_background()` at the top. (The solution lives one folder deeper, so it first adds the lesson folder to `sys.path` — the list of folders Python searches for modules, Lesson 13.)

✅ Solution: [`solutions/ex5_ai_client.py`](solutions/ex5_ai_client.py)

---

➡️ **Next:** Lesson 15 — Classes (OOP basics): understanding the objects inside SDKs like boto3
