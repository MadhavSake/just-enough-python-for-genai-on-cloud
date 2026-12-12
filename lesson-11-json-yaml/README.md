# Lesson 11 — JSON & YAML: The Language of Cloud and AI

🌐 **English** | [हिंदी](README.hi.md)

🎯 **Interview prep:** [Interview questions & answers](interview-questions.md) for this lesson

Every AI model and cloud service talks in **JSON**: when you ask Amazon Bedrock a question, the answer comes back as JSON; when you list your servers with boto3, you get JSON. And almost every config file in DevOps — Kubernetes manifests, CI pipelines, app settings — is **YAML**. This lesson teaches you to read, write and dig into both.

The good news: you already know them! JSON and YAML turn into the **dicts and lists** from Lessons 04 and 07.

Each topic has its own file. Run them one by one, in order:

| # | Topic | File |
|---|---|---|
| 1 | JSON basics | [`01_json_basics.py`](01_json_basics.py) |
| 2 | Reading and writing JSON files | [`02_json_files.py`](02_json_files.py) |
| 3 | Reading nested JSON (real API responses) | [`03_nested_json.py`](03_nested_json.py) |
| 4 | JSON as a config file | [`04_json_config.py`](04_json_config.py) |
| 5 | YAML basics | [`05_yaml_basics.py`](05_yaml_basics.py) |
| 6 | Reading a Kubernetes manifest | [`06_k8s_manifest.py`](06_k8s_manifest.py) |
| 7 | Real-world example | [`07_real_world_example.py`](07_real_world_example.py) |

**Sample data** in [`sample_data/`](sample_data/):

| File | What it is |
|---|---|
| `bedrock_response.json` | a simplified AI answer in the shape Amazon Bedrock returns |
| `ec2_instances.json` | servers in the shape boto3 returns for AWS EC2 |
| `prices.json` | the cost estimator's price catalog, now outside the code |
| `app_config.yaml` | an app config file |
| `deployment.yaml` | a Kubernetes Deployment + Service |

### ⚙️ One-time setup for Parts 5–7 (YAML)
`json` is built into Python, but YAML needs the **PyYAML** library. Install it once:
```powershell
pip install pyyaml
```
`pip` downloads and installs extra Python libraries. You'll learn it properly in Lesson 13 — for now, this one command is all you need.

```powershell
python lesson-11-json-yaml\01_json_basics.py
```

---

## 1. JSON basics

▶️ Code: [`01_json_basics.py`](01_json_basics.py) · Run: `python lesson-11-json-yaml\01_json_basics.py`

**JSON** (JavaScript Object Notation) is a text format for data. It looks almost exactly like a Python dict:

```json
{"name": "web-1", "cpu": 72.5, "running": true, "tags": ["prod", "web"], "owner": null}
```

| JSON | Python |
|---|---|
| `{ }` object | `dict` |
| `[ ]` array | `list` |
| `"text"` | `str` |
| `42`, `72.5` | `int`, `float` |
| `true` / `false` | `True` / `False` |
| `null` | `None` |

⚠️ JSON rules are **stricter** than Python: only **double quotes** `"`, no trailing commas, no comments.

The `json` module converts between the two:

| Function | Converts | Remember it as |
|---|---|---|
| `json.dumps(data)` | Python → JSON **string** | "dump **s**tring" |
| `json.loads(text)` | JSON **string** → Python | "load **s**tring" |

```python
import json
text = json.dumps(server)              # '{"name": "web-1", ...}'
pretty = json.dumps(server, indent=2)  # nicely indented, easy to read
data = json.loads('{"status": "ok", "count": 3}')
data["count"] + 1                      # 4 — it's a real dict now
```

### 🌍 Where is this used in real projects?
- **Cloud:** every cloud API sends and receives JSON; CloudWatch and most log tools store logs as JSON
- **GenAI:** the request you send to an AI model and the answer you get back are both JSON

---

## 2. Reading and writing JSON files

▶️ Code: [`02_json_files.py`](02_json_files.py) · Run: `python lesson-11-json-yaml\02_json_files.py`

For **files**, use the versions **without** the `s`:

| Function | Does |
|---|---|
| `json.load(f)` | reads JSON from an open **file** → Python |
| `json.dump(data, f)` | writes Python data to an open **file** as JSON |

```python
with open("prices.json", encoding="utf-8") as f:
    prices = json.load(f)

with open("inventory.json", "w", encoding="utf-8") as f:
    json.dump(inventory, f, indent=2)
```

**Non-English text:** by default, `json.dumps` escapes characters like Hindi into codes (`"स..."`). Add `ensure_ascii=False` to keep them readable:

```python
json.dumps({"message": "सर्वर चालू है"}, ensure_ascii=False)
```

### 🌍 Where is this used in real projects?
- **Cloud:** save an inventory or a report as JSON so another tool (or a dashboard) can read it
- **GenAI:** save AI answers, prompts and test results as JSON files

---

## 3. Reading nested JSON (real API responses)

▶️ Code: [`03_nested_json.py`](03_nested_json.py) · Run: `python lesson-11-json-yaml\03_nested_json.py`

Real API responses are deeply nested. Here's a simplified answer from **Amazon Bedrock** (Lesson 22):

```json
{
  "output": {"message": {"role": "assistant", "content": [{"text": "Your pod is restarting because..."}]}},
  "usage": {"inputTokens": 52, "outputTokens": 24, "totalTokens": 76}
}
```

Read it **step by step, left to right** — exactly like Lesson 07's nested data:

```python
answer = response["output"]["message"]["content"][0]["text"]
#               dict      dict       list of dicts  [0]  key
```

💡 Stuck on a deep path? Print one level at a time: `print(response["output"])`, then `print(response["output"]["message"])`, and so on.

**Safe reading** with `get()`, for keys that may be missing:
```python
cache = response.get("usage", {}).get("cacheReadTokens", 0)
```

**Cloud responses** have the same style. AWS returns servers inside `Reservations`, so you loop twice — and tags come as a **list** of `{"Key": ..., "Value": ...}`, which you can turn into a normal dict:

```python
for reservation in ec2["Reservations"]:
    for inst in reservation["Instances"]:
        tags = {t["Key"]: t["Value"] for t in inst.get("Tags", [])}
        print(inst["InstanceId"], tags.get("Name", "<no name>"))
```

### 🌍 Where is this used in real projects?
- **Cloud:** boto3 and the Google Cloud SDK return nested data like this for every call — this is a skill you'll use daily
- **GenAI:** getting the answer text and token usage out of every AI response

---

## 4. JSON as a config file

▶️ Code: [`04_json_config.py`](04_json_config.py) · Run: `python lesson-11-json-yaml\04_json_config.py`

In Lesson 09 the prices lived **inside** the code. Now they live in [`prices.json`](sample_data/prices.json), so they can change **without touching the code**:

```python
def load_prices(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)
```

Combine **defaults** with settings from a file using dict merge (Lesson 07):
```python
settings = DEFAULTS | json.loads(user_settings_text)
```

JSON is also handy for **saving state** — so a program remembers things after it restarts (last run time, how many servers it checked...).

### 🌍 Where is this used in real projects?
- **Cloud:** prices, region lists, alert thresholds and feature flags in JSON files that ops teams can edit
- **GenAI:** prompt templates and model settings (`model`, `temperature`, `max_tokens`) stored in a config file, so you can switch models without changing code

---

## 5. YAML basics

▶️ Code: [`05_yaml_basics.py`](05_yaml_basics.py) · Run: `python lesson-11-json-yaml\05_yaml_basics.py` *(needs `pip install pyyaml`)*

**YAML** holds the same kind of data as JSON, but is easier for humans to write:

```yaml
# Comments are allowed!
app:
  name: payments-api
  port: 8080
  debug: false
environments:
  - dev
  - staging
  - prod
```

| | JSON | YAML |
|---|---|---|
| Structure | `{ }` and `[ ]` | **indentation** (spaces) |
| List items | `["dev", "prod"]` | lines starting with `- ` |
| Quotes | always needed for text | usually optional |
| Comments | ❌ | ✅ `#` |
| Mainly used for | APIs, data exchange | config files written by people |

```python
import yaml
with open("app_config.yaml", encoding="utf-8") as f:
    config = yaml.safe_load(f)            # -> normal dicts and lists
config["app"]["port"]                      # 8080 (a real int)

text = yaml.safe_dump(data, sort_keys=False)   # Python -> YAML text
```

⚠️ Always use **`safe_load`**, not `load`. `safe_load` only creates plain data, while `load` can run code hidden in a file you don't trust.

### 🌍 Where is this used in real projects?
- **Cloud:** Kubernetes manifests, Helm values, GitHub Actions workflows, Docker Compose, Ansible playbooks, CloudFormation templates — all YAML
- **GenAI:** many AI tools keep prompt libraries and agent settings in YAML files

---

## 6. Reading a Kubernetes manifest

▶️ Code: [`06_k8s_manifest.py`](06_k8s_manifest.py) · Run: `python lesson-11-json-yaml\06_k8s_manifest.py` *(needs `pip install pyyaml`)*

One YAML file can contain **several documents**, separated by `---`. [`deployment.yaml`](sample_data/deployment.yaml) has a Deployment and a Service. `safe_load_all` gives you each one:

```python
with open("deployment.yaml", encoding="utf-8") as f:
    docs = list(yaml.safe_load_all(f))

deployment = next(d for d in docs if d["kind"] == "Deployment")
containers = deployment["spec"]["template"]["spec"]["containers"]
```

💡 `next(d for d in docs if ...)` means *"give me the **first** item that matches"*. It's like a list comprehension in round brackets that stops at the first match.

Output:
```
2 documents found
- Deployment: payments-api
- Service: payments-api
Replicas: 3
  container api          image tag: 1.4.2   limits: {'memory': '512Mi', 'cpu': '500m'}
  container log-shipper  image tag: latest  limits: None
```

### 🌍 Where is this used in real projects?
- **Cloud:** automated checks before deploying — no `latest` image tags, every container has resource limits, replicas > 1 in production. Tools like this run in CI pipelines on every pull request.

---

## 7. Real-world example: everything together

▶️ Code: [`07_real_world_example.py`](07_real_world_example.py) · Run: `python lesson-11-json-yaml\07_real_world_example.py` *(needs `pip install pyyaml`)*

| Task | Tools used |
|---|---|
| Read the AI answer, token usage and cost from an API response | nested JSON, `json.loads` |
| Turn an AI answer written as JSON into data (**structured output**) | `json.loads` on the AI's text |
| Save chat history as **JSON Lines** (one JSON object per line) | `json.dumps` + append mode |
| List running servers with their Name tag | nested loops, tags list → dict |
| Check a Kubernetes manifest for risky settings | `yaml.safe_load_all`, `next()` |

Output (first run):
```
Answer: Your pod is restarting because it runs out of memory. Increase the memory limit or fix the memory leak.
Tokens in/out: 52/24 | cost: $0.00052
Severity: HIGH -> increase memory limit
History file has 2 messages
Running: web-1 (t3.medium), i-0a1b2c3d4e5f60003 (m5.large)
Container api: OK
Container log-shipper: uses 'latest' image tag; no resource limits
```

💡 **Structured output:** you can ask an AI to *"answer only in JSON with the keys severity, service and action"*. Its answer is still **text**, so you turn it into a dict with `json.loads()`. This is how AI apps get answers that code can use — you'll do it for real in Lesson 24.

💡 **JSON Lines** (`.jsonl`) stores one JSON object per line. You can **append** new records without rewriting the whole file, which makes it popular for logs, chat history and AI training data. Each run of this script adds 2 more messages.

---

## ⚠️ Common mistakes

### 1. Single quotes in JSON
```python
❌ json.loads("{'name': 'web-1'}")
```
```
json.decoder.JSONDecodeError: Expecting property name enclosed in double quotes: line 1 column 2 (char 1)
```
```python
✅ json.loads('{"name": "web-1"}')
```
JSON allows **only double quotes**. (Printing a Python dict shows single quotes — that is **not** JSON. Use `json.dumps()` to get real JSON.)

### 2. A trailing comma
```python
❌ json.loads('{"a": 1,}')
```
```
json.decoder.JSONDecodeError: Illegal trailing comma before end of object: line 1 column 8 (char 7)
```
✅ Remove the last comma. Python allows it, JSON doesn't.

### 3. `loads` on something that's already a dict
```python
❌ json.loads({"a": 1})
```
```
TypeError: the JSON object must be str, bytes or bytearray, not dict
```
✅ `loads` turns **text** into a dict. If you already have a dict, just use it.

### 4. Mixing up `load` and `loads`
```python
❌ json.load('{"a": 1}')
```
```
AttributeError: 'str' object has no attribute 'read'
```
✅ `json.load(file)` for files, `json.loads(text)` for strings. The `s` means **s**tring.

### 5. Saving a set (or another non-JSON type)
```python
❌ json.dumps({"tags": {"prod"}})
```
```
TypeError: Object of type set is not JSON serializable
```
```python
✅ json.dumps({"tags": sorted({"prod"})})     # turn the set into a list
```
JSON only knows dicts, lists, strings, numbers, `true`/`false` and `null`.

### 6. Number keys become text 🔴 (no error, different keys!)
```python
❌ json.loads(json.dumps({1: "a"}))     # {'1': 'a'} — the key is now "1", not 1
```
JSON object keys are **always strings**. After a round trip, `data[1]` fails with `KeyError` — use `data["1"]`, or use string keys from the start.

### 7. `yaml.load` without a Loader
```python
❌ yaml.load("a: 1")
```
```
TypeError: load() missing 1 required positional argument: 'Loader'
```
```python
✅ yaml.safe_load("a: 1")
```

### 8. Tabs in YAML
```yaml
❌ app:
→   name: x        # a TAB character
```
```
yaml.scanner.ScannerError: while scanning for the next token
found character '\t' that cannot start any token
```
✅ YAML allows **only spaces** for indentation. Set VS Code to insert spaces (it does by default for `.yaml` files).

### 9. Wrong indentation in YAML
```yaml
❌ app:
  name: x
   port: 1         # one extra space
```
```
yaml.scanner.ScannerError: mapping values are not allowed here
```
✅ Keys at the same level must start in the **same column**.

### 10. YAML guesses types 🔴 (no error, wrong values!)
```python
❌ yaml.safe_load("country: NO\nversion: 1.10\nenabled: yes")
# {'country': False, 'version': 1.1, 'enabled': True}
```
```yaml
✅ country: "NO"
   version: "1.10"
```
PyYAML follows an older YAML rule where `yes`, `no`, `on`, `off` (any case) become booleans, and `1.10` is a float (= `1.1`). **Put quotes around values that must stay text** — country codes, version numbers, IDs. This is famous enough to have a name: *"the Norway problem"*.

---

## Quick recap

| Concept | Example |
|---|---|
| Python → JSON text | `json.dumps(data, indent=2)` |
| JSON text → Python | `json.loads(text)` |
| Read JSON file | `json.load(f)` |
| Write JSON file | `json.dump(data, f, indent=2)` |
| Keep non-English text | `ensure_ascii=False` |
| Nested access | `resp["output"]["message"]["content"][0]["text"]` |
| Safe nested access | `resp.get("usage", {}).get("totalTokens", 0)` |
| Tags list → dict | `{t["Key"]: t["Value"] for t in tags}` |
| Read YAML | `yaml.safe_load(f)` |
| Several YAML docs | `yaml.safe_load_all(f)` |
| Write YAML | `yaml.safe_dump(data, sort_keys=False)` |
| First match | `next(d for d in docs if d["kind"] == "Deployment")` |
| JSON Lines | one `json.dumps(record)` per line |

---

## 🏋️ Exercises

Create each file inside the `lesson-11-json-yaml` folder and run it. Try first, then check the solution.

### Exercise 1 — Dict to JSON and back 🟢 Easy
Create `ex1_dict_to_json.py` with:
```python
server = {"name": "web-1", "region": "ap-south-1", "cpu": 72.5, "running": True, "owner": None}
```
Print it as pretty JSON, convert it back and check it's the same, then save it to `output/server.json`:
```
{
  "name": "web-1",
  "region": "ap-south-1",
  "cpu": 72.5,
  "running": true,
  "owner": null
}
Same after round trip: True
Saved server.json
```
✅ Solution: [`solutions/ex1_dict_to_json.py`](solutions/ex1_dict_to_json.py)

### Exercise 2 — Read the price catalog 🟢 Easy
Create `ex2_read_prices.py`. Load `sample_data/prices.json` and print:
```
Types in catalog : 5
Cheapest         : t3.micro ($7.59/month)
Most expensive   : c5.xlarge ($124.10/month)
With 8 GB RAM    : ['m5.large', 'c5.xlarge']
```
💡 Use `hours_per_month` from the file, not a number typed in your code.

✅ Solution: [`solutions/ex2_read_prices.py`](solutions/ex2_read_prices.py)

### Exercise 3 — EC2 inventory report 🟡 Medium
Create `ex3_ec2_report.py`. Read `sample_data/ec2_instances.json` (the shape AWS returns) and print a table. Use `<no name>` when there's no `Name` tag, and count instances by state:
```
Instance ID          Name        Type       State    AZ
i-0a1b2c3d4e5f60001  web-1       t3.medium  running  ap-south-1a
i-0a1b2c3d4e5f60002  web-2       t3.medium  stopped  ap-south-1b
i-0a1b2c3d4e5f60003  <no name>   m5.large   running  ap-south-1a
By state: {'running': 2, 'stopped': 1}
```
✅ Solution: [`solutions/ex3_ec2_report.py`](solutions/ex3_ec2_report.py)

### Exercise 4 — Kubernetes manifest checker 🟡 Medium
Create `ex4_k8s_checker.py`. Read `sample_data/deployment.yaml` and, for every container in every Deployment, report:
- an image tag that is `latest` (or missing)
- a missing memory limit
- a missing CPU limit

Print:
```
Deployment payments-api (3 replicas)
  api          OK
  log-shipper  image tag is 'latest' (not pinned); no memory limit; no CPU limit
Problems found: 3
```
✅ Solution: [`solutions/ex4_k8s_checker.py`](solutions/ex4_k8s_checker.py)

### Exercise 5 — Parse structured output from an AI answer 🔴 Hard
AI models often wrap JSON in a markdown code block and add sentences around it. Create `ex5_ai_structured_output.py` with this AI answer:
````python
ai_answer = """Here is the incident analysis you asked for:
```json
{
  "service": "auth-service",
  "severity": "medium",
  "summary": "Repeated database timeouts during login",
  "actions": ["check database connections", "increase timeout to 60 s"]
}
```
Let me know if you need more details."""
````
1. Write `extract_json(text)` that takes the part from the first `{` to the last `}` and parses it
2. Check that the keys `service`, `severity`, `summary` and `actions` are all there (use a set)
3. Print the incident and append it to `output/incidents.jsonl`

```
Service : auth-service
Severity: MEDIUM
Summary : Repeated database timeouts during login
  1. check database connections
  2. increase timeout to 60 s
Saved to incidents.jsonl
```
💡 `text.find("{")` gives the first position, `text.rfind("}")` the last one.

✅ Solution: [`solutions/ex5_ai_structured_output.py`](solutions/ex5_ai_structured_output.py)

---

➡️ **Next:** Lesson 12 — Error handling: scripts that don't crash
