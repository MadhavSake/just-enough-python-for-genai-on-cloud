# Lesson 14 — Interview Questions & Answers

🌐 **English** | [हिंदी](interview-questions.hi.md) · ⬅️ [Back to lesson](README.md)

Levels: 🟢 Basic · 🟡 Intermediate · 🔴 Tricky

---

### 1. What is an API? What is a REST API? 🟢

<details>
<summary>👀 Show answer</summary>

An **API** is a defined way for programs to talk to each other. A **REST API** is a web API that uses HTTP: resources have URLs (`/users/1`), you act on them with HTTP methods (`GET`, `POST`, `PUT`, `DELETE`), and data is usually exchanged as JSON.

</details>

---

### 2. What are the main HTTP methods? 🟢

<details>
<summary>👀 Show answer</summary>

| Method | Purpose | Has a body? |
|---|---|---|
| `GET` | read | no |
| `POST` | create / process | yes |
| `PUT` | replace | yes |
| `PATCH` | partly update | yes |
| `DELETE` | remove | usually no |

</details>

---

### 3. What do the status code ranges mean? 🟢

<details>
<summary>👀 Show answer</summary>

- `2xx` — success (`200` OK, `201` Created, `204` No Content)
- `3xx` — redirect
- `4xx` — **client** error: your request is wrong (`400`, `401`, `403`, `404`, `429`)
- `5xx` — **server** error (`500`, `502`, `503`, `504`)

</details>

---

### 4. What is the difference between `401` and `403`? 🟡

<details>
<summary>👀 Show answer</summary>

- `401 Unauthorized` — the server doesn't know who you are: the key/token is missing or invalid
- `403 Forbidden` — the server knows who you are, but you're **not allowed** to do this

</details>

---

### 5. Does `requests` raise an exception for a `404` or `500` response? 🟡

<details>
<summary>👀 Show answer</summary>

No. The response comes back normally with that status code. Call `response.raise_for_status()` to raise `requests.HTTPError` for any `4xx`/`5xx`, or check `response.ok` / `response.status_code` yourself.

</details>

---

### 6. What is the difference between `params=`, `data=` and `json=`? 🟡

<details>
<summary>👀 Show answer</summary>

- `params=` — added to the **URL** as a query string (`?userId=2`)
- `data=` — sent in the body as a **form** (`application/x-www-form-urlencoded`)
- `json=` — sent in the body as **JSON**, and sets `Content-Type: application/json`

Most modern APIs, including AI APIs, expect `json=`.

</details>

---

### 7. Why should you always set a timeout? 🟢

<details>
<summary>👀 Show answer</summary>

`requests` has **no default timeout** — if the server never answers, your program waits forever. In a scheduled job or a web app, one hung call can block everything. `timeout=(connect, read)` lets you set separate limits.

</details>

---

### 8. Which errors should you retry when calling an API? 🟡

<details>
<summary>👀 Show answer</summary>

**Retry:** timeouts, connection errors, `429` (rate limit), `500`, `502`, `503`, `504`.
**Don't retry:** `400`, `401`, `403`, `404` — they'll fail the same way every time.
Use exponential backoff, a maximum number of attempts, and respect the `Retry-After` header.

</details>

---

### 9. What is rate limiting? How should a client handle `429`? 🟡

<details>
<summary>👀 Show answer</summary>

APIs limit how many requests you can send per second/minute. When you go over, they return `429 Too Many Requests`, often with a `Retry-After` header saying how long to wait. The client should wait at least that long, retry with backoff, and ideally **slow down** its request rate.

</details>

---

### 10. What is a Bearer token? 🟢

<details>
<summary>👀 Show answer</summary>

A token (often an API key) sent in the header `Authorization: Bearer <token>`. "Bearer" means *whoever holds this token gets access* — so it must be kept secret, sent only over HTTPS, and never committed to code.

</details>

---

### 11. What is a `requests.Session` and why use it? 🟡

<details>
<summary>👀 Show answer</summary>

A Session keeps **settings** (headers like the API key, cookies) for all its requests and **reuses the TCP connection** (connection pooling). For many calls to the same host, it's simpler and noticeably faster than calling `requests.get()` each time.

</details>

---

### 12. What is the exception hierarchy in `requests`? 🔴

<details>
<summary>👀 Show answer</summary>

All errors inherit from `requests.RequestException`, including:
- `requests.ConnectionError` — can't connect
- `requests.Timeout` — no answer in time (`ConnectTimeout`, `ReadTimeout`)
- `requests.HTTPError` — from `raise_for_status()`
- `requests.JSONDecodeError` — from `.json()` on non-JSON content

Catching `requests.RequestException` catches all of them.

</details>

---

### 13. What is idempotency? Why does it matter for retries? 🔴

<details>
<summary>👀 Show answer</summary>

An operation is **idempotent** if doing it twice has the same effect as doing it once. `GET`, `PUT` and `DELETE` are idempotent; `POST` usually isn't. Retrying a `POST` that actually succeeded (but whose response was lost) can create duplicates — e.g. two payments or two servers. Many APIs accept an **idempotency key** header to make retries safe.

</details>

---

### 14. What is pagination? 🟡

<details>
<summary>👀 Show answer</summary>

APIs return large lists in **pages** (e.g. 100 items at a time). You request the next page with parameters like `page=2`, `offset=100`, or a `next_token`/`next` link from the previous response, and loop until there are no more pages. Cloud SDKs (boto3 "paginators") do this for you.

</details>

---

### 15. Why use `params=` instead of building the URL with an f-string? 🟢

<details>
<summary>👀 Show answer</summary>

`params=` **URL-encodes** values correctly — spaces, `&`, `#`, `/` and non-English characters. A hand-built URL breaks (or worse, changes meaning) when a value contains these characters.

</details>

---

### 16. What is the difference between HTTP and HTTPS? 🟢

<details>
<summary>👀 Show answer</summary>

HTTPS is HTTP **encrypted** with TLS. Anyone between you and the server can read and change plain HTTP traffic — including API keys. Always use HTTPS for real APIs (`http://` is fine only for local servers like `127.0.0.1`).

</details>

---

## 🌍 Real-world scenario questions

### 17. Your script sometimes hangs for hours when calling an internal API. What's the most likely cause and fix? 🟢

<details>
<summary>👀 Show answer</summary>

No timeout. Add `timeout=(3, 30)` (or similar) to every call, and handle `requests.Timeout`.

</details>

### 18. An AI API returns `429` during a batch job. How do you handle it? 🟡

<details>
<summary>👀 Show answer</summary>

Read `Retry-After` (if present) and wait that long; otherwise use exponential backoff with jitter. Cap the number of attempts, log failures and continue with the next item. Long-term: lower the request rate, batch requests, or ask for a higher quota.

</details>

### 19. Your code does `response.json()["name"]` and crashes with `KeyError`, but the URL looks right. What do you check? 🟡

<details>
<summary>👀 Show answer</summary>

The **status code**. A `404` or `401` often returns an error JSON (or `{}`) without the fields you expect. Call `raise_for_status()` before reading the body, and log `response.status_code` and `response.text` when something looks wrong.

</details>

### 20. How would you send a deployment alert to a Slack channel from Python? 🟡

<details>
<summary>👀 Show answer</summary>

Create an incoming webhook in Slack (it gives you a secret URL), store the URL in an environment variable, then:
```python
requests.post(os.environ["SLACK_WEBHOOK_URL"], json={"text": "Deploy of payments-api failed"}, timeout=10).raise_for_status()
```

</details>

### 21. Should you use an AI provider's SDK or call its HTTP API directly with `requests`? 🔴

<details>
<summary>👀 Show answer</summary>

Usually the **SDK**: it handles authentication (e.g. AWS request signing for Bedrock), retries, timeouts, streaming and pagination, and gives typed responses. Calling HTTP directly is useful for learning, debugging, unsupported languages, or very simple cases — and knowing how it works underneath makes SDK errors much easier to understand.

</details>
