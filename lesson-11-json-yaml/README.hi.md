# Lesson 11 — JSON और YAML: Cloud और AI की language

🌐 [English](README.md) | **हिंदी**

🎯 **Interview prep:** इस lesson के [Interview questions और answers](interview-questions.hi.md)

हर AI model और cloud service **JSON** में बात करती है: Amazon Bedrock से question पूछें तो answer JSON में आता है; boto3 से अपने servers की list निकालें तो JSON मिलता है। और DevOps की लगभग हर config file, जैसे Kubernetes manifests, CI pipelines और app settings, **YAML** में होती है। इस lesson में आप दोनों को read, write और explore करना सीखेंगे।

अच्छी बात यह है कि आप इन्हें पहले से जानते हैं! JSON और YAML, Lessons 04 और 07 वाली **dicts और lists** में बदल जाते हैं।

हर topic की अपनी अलग file है। इन्हें order में एक-एक करके run करें:

| # | Topic | File |
|---|---|---|
| 1 | JSON basics | [`01_json_basics.py`](01_json_basics.py) |
| 2 | JSON files पढ़ना और लिखना | [`02_json_files.py`](02_json_files.py) |
| 3 | Nested JSON पढ़ना (real API responses) | [`03_nested_json.py`](03_nested_json.py) |
| 4 | Config file के रूप में JSON | [`04_json_config.py`](04_json_config.py) |
| 5 | YAML basics | [`05_yaml_basics.py`](05_yaml_basics.py) |
| 6 | Kubernetes manifest पढ़ना | [`06_k8s_manifest.py`](06_k8s_manifest.py) |
| 7 | Real-world example | [`07_real_world_example.py`](07_real_world_example.py) |

[`sample_data/`](sample_data/) में **sample data**:

| File | यह क्या है |
|---|---|
| `bedrock_response.json` | Amazon Bedrock जिस shape में answer देता है, उसका simplified AI answer |
| `ec2_instances.json` | AWS EC2 के लिए boto3 जिस shape में servers देता है |
| `prices.json` | cost estimator का price catalog, अब code से बाहर |
| `app_config.yaml` | एक app config file |
| `deployment.yaml` | एक Kubernetes Deployment + Service |

### ⚙️ Parts 5–7 (YAML) के लिए एक बार का setup
`json` Python में built-in है, लेकिन YAML के लिए **PyYAML** library चाहिए। इसे एक बार install करें:
```powershell
pip install pyyaml
```
`pip` extra Python libraries download और install करता है। इसे आप Lesson 13 में ठीक से सीखेंगे। अभी के लिए बस यही एक command काफ़ी है।

```powershell
python lesson-11-json-yaml\01_json_basics.py
```

---

## 1. JSON basics

▶️ Code: [`01_json_basics.py`](01_json_basics.py) · Run: `python lesson-11-json-yaml\01_json_basics.py`

**JSON** (JavaScript Object Notation) data के लिए एक text format है। यह लगभग Python dict जैसा ही दिखता है:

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

⚠️ JSON के rules Python से **ज़्यादा strict** हैं: सिर्फ़ **double quotes** `"`, कोई trailing comma नहीं, कोई comment नहीं।

`json` module दोनों के बीच convert करता है:

| Function | क्या convert करता है | ऐसे याद रखें |
|---|---|---|
| `json.dumps(data)` | Python → JSON **string** | "dump **s**tring" |
| `json.loads(text)` | JSON **string** → Python | "load **s**tring" |

```python
import json
text = json.dumps(server)              # '{"name": "web-1", ...}'
pretty = json.dumps(server, indent=2)  # अच्छे से indented, पढ़ने में easy
data = json.loads('{"status": "ok", "count": 3}')
data["count"] + 1                      # 4, अब यह real dict है
```

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** हर cloud API JSON भेजती और receive करती है; CloudWatch और ज़्यादातर log tools logs को JSON में store करते हैं
- **GenAI:** AI model को भेजी गई request और वापस मिला answer, दोनों JSON होते हैं

---

## 2. JSON files पढ़ना और लिखना

▶️ Code: [`02_json_files.py`](02_json_files.py) · Run: `python lesson-11-json-yaml\02_json_files.py`

**Files** के लिए `s` **के बिना** वाले versions use करें:

| Function | क्या करता है |
|---|---|
| `json.load(f)` | open **file** से JSON पढ़ता है → Python |
| `json.dump(data, f)` | Python data को open **file** में JSON की तरह लिखता है |

```python
with open("prices.json", encoding="utf-8") as f:
    prices = json.load(f)

with open("inventory.json", "w", encoding="utf-8") as f:
    json.dump(inventory, f, indent=2)
```

**Non-English text:** default में `json.dumps` Hindi जैसे characters को codes में escape कर देता है (`"स..."`)। इन्हें readable रखने के लिए `ensure_ascii=False` add करें:

```python
json.dumps({"message": "सर्वर चालू है"}, ensure_ascii=False)
```

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** inventory या report को JSON में save करना, ताकि कोई दूसरा tool (या dashboard) उसे पढ़ सके
- **GenAI:** AI answers, prompts और test results को JSON files में save करना

---

## 3. Nested JSON पढ़ना (real API responses)

▶️ Code: [`03_nested_json.py`](03_nested_json.py) · Run: `python lesson-11-json-yaml\03_nested_json.py`

Real API responses बहुत nested होते हैं। यह **Amazon Bedrock** (Lesson 22) का simplified answer है:

```json
{
  "output": {"message": {"role": "assistant", "content": [{"text": "Your pod is restarting because..."}]}},
  "usage": {"inputTokens": 52, "outputTokens": 24, "totalTokens": 76}
}
```

इसे **step by step, left से right** पढ़ें, बिल्कुल Lesson 07 के nested data की तरह:

```python
answer = response["output"]["message"]["content"][0]["text"]
#               dict      dict       dicts की list  [0]  key
```

💡 किसी गहरे path पर अटक गए? एक-एक level print करें: `print(response["output"])`, फिर `print(response["output"]["message"])`, और ऐसे ही आगे।

जो keys missing हो सकती हैं, उनके लिए `get()` से **safe reading**:
```python
cache = response.get("usage", {}).get("cacheReadTokens", 0)
```

**Cloud responses** भी इसी style के होते हैं। AWS servers को `Reservations` के अंदर देता है, इसलिए दो बार loop चलाना पड़ता है। और tags `{"Key": ..., "Value": ...}` की **list** में आते हैं, जिसे आप normal dict में बदल सकते हैं:

```python
for reservation in ec2["Reservations"]:
    for inst in reservation["Instances"]:
        tags = {t["Key"]: t["Value"] for t in inst.get("Tags", [])}
        print(inst["InstanceId"], tags.get("Name", "<no name>"))
```

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** boto3 और Google Cloud SDK हर call के लिए ऐसा ही nested data return करते हैं। यह skill आप रोज़ use करेंगे
- **GenAI:** हर AI response से answer text और token usage निकालना

---

## 4. Config file के रूप में JSON

▶️ Code: [`04_json_config.py`](04_json_config.py) · Run: `python lesson-11-json-yaml\04_json_config.py`

Lesson 09 में prices code के **अंदर** थीं। अब ये [`prices.json`](sample_data/prices.json) में हैं, इसलिए **code को छुए बिना** बदल सकती हैं:

```python
def load_prices(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)
```

Dict merge (Lesson 07) से **defaults** को file की settings के साथ combine करें:
```python
settings = DEFAULTS | json.loads(user_settings_text)
```

JSON **state save** करने के लिए भी useful है, ताकि program restart होने के बाद भी चीज़ें याद रखे (last run time, कितने servers check किए...)।

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** prices, region lists, alert thresholds और feature flags JSON files में, जिन्हें ops teams edit कर सकती हैं
- **GenAI:** prompt templates और model settings (`model`, `temperature`, `max_tokens`) config file में रखना, ताकि code बदले बिना model switch कर सकें

---

## 5. YAML basics

▶️ Code: [`05_yaml_basics.py`](05_yaml_basics.py) · Run: `python lesson-11-json-yaml\05_yaml_basics.py` *(`pip install pyyaml` चाहिए)*

**YAML** में JSON जैसा ही data होता है, लेकिन इसे इंसानों के लिए लिखना easy है:

```yaml
# Comments allowed हैं!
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
| Structure | `{ }` और `[ ]` | **indentation** (spaces) |
| List items | `["dev", "prod"]` | `- ` से start होने वाली lines |
| Quotes | text के लिए हमेशा ज़रूरी | आम तौर पर optional |
| Comments | ❌ | ✅ `#` |
| मुख्य रूप से किसके लिए | APIs, data exchange | लोगों द्वारा लिखी config files |

```python
import yaml
with open("app_config.yaml", encoding="utf-8") as f:
    config = yaml.safe_load(f)            # -> normal dicts और lists
config["app"]["port"]                      # 8080 (real int)

text = yaml.safe_dump(data, sort_keys=False)   # Python -> YAML text
```

⚠️ हमेशा **`safe_load`** use करें, `load` नहीं। `safe_load` सिर्फ़ plain data बनाता है, जबकि `load` किसी अनजान file में छुपा code भी run कर सकता है।

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** Kubernetes manifests, Helm values, GitHub Actions workflows, Docker Compose, Ansible playbooks, CloudFormation templates, सब YAML हैं
- **GenAI:** कई AI tools prompt libraries और agent settings YAML files में रखते हैं

---

## 6. Kubernetes manifest पढ़ना

▶️ Code: [`06_k8s_manifest.py`](06_k8s_manifest.py) · Run: `python lesson-11-json-yaml\06_k8s_manifest.py` *(`pip install pyyaml` चाहिए)*

एक YAML file में `---` से अलग किए गए **कई documents** हो सकते हैं। [`deployment.yaml`](sample_data/deployment.yaml) में एक Deployment और एक Service है। `safe_load_all` आपको हर एक देता है:

```python
with open("deployment.yaml", encoding="utf-8") as f:
    docs = list(yaml.safe_load_all(f))

deployment = next(d for d in docs if d["kind"] == "Deployment")
containers = deployment["spec"]["template"]["spec"]["containers"]
```

💡 `next(d for d in docs if ...)` का मतलब है *"जो **पहला** item match करे, वह दो"*। यह round brackets वाली list comprehension जैसा है, जो पहले match पर रुक जाता है।

Output:
```
2 documents found
- Deployment: payments-api
- Service: payments-api
Replicas: 3
  container api          image tag: 1.4.2   limits: {'memory': '512Mi', 'cpu': '500m'}
  container log-shipper  image tag: latest  limits: None
```

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** deploy करने से पहले automated checks: कोई `latest` image tag नहीं, हर container में resource limits, production में replicas > 1। ऐसे tools हर pull request पर CI pipelines में चलते हैं।

---

## 7. Real-world example: सब कुछ एक साथ

▶️ Code: [`07_real_world_example.py`](07_real_world_example.py) · Run: `python lesson-11-json-yaml\07_real_world_example.py` *(`pip install pyyaml` चाहिए)*

| Task | Use हुए tools |
|---|---|
| API response से AI answer, token usage और cost पढ़ना | nested JSON, `json.loads` |
| JSON में लिखे AI answer को data में बदलना (**structured output**) | AI के text पर `json.loads` |
| Chat history को **JSON Lines** में save करना (हर line में एक JSON object) | `json.dumps` + append mode |
| Running servers को उनके Name tag के साथ list करना | nested loops, tags list → dict |
| Kubernetes manifest में risky settings check करना | `yaml.safe_load_all`, `next()` |

Output (पहली बार run करने पर):
```
Answer: Your pod is restarting because it runs out of memory. Increase the memory limit or fix the memory leak.
Tokens in/out: 52/24 | cost: $0.00052
Severity: HIGH -> increase memory limit
History file has 2 messages
Running: web-1 (t3.medium), i-0a1b2c3d4e5f60003 (m5.large)
Container api: OK
Container log-shipper: uses 'latest' image tag; no resource limits
```

💡 **Structured output:** आप AI से कह सकते हैं *"सिर्फ़ JSON में answer दो, जिसमें severity, service और action keys हों"*। उसका answer फिर भी **text** होता है, इसलिए `json.loads()` से उसे dict में बदलते हैं। AI apps ऐसे ही answers पाते हैं जिन्हें code use कर सके। आप Lesson 24 में यह real में करेंगे।

💡 **JSON Lines** (`.jsonl`) हर line में एक JSON object store करता है। पूरी file दोबारा लिखे बिना new records **append** कर सकते हैं, इसलिए यह logs, chat history और AI training data के लिए popular है। इस script का हर run 2 और messages add करता है।

---

## ⚠️ Common mistakes

### 1. JSON में single quotes
```python
❌ json.loads("{'name': 'web-1'}")
```
```
json.decoder.JSONDecodeError: Expecting property name enclosed in double quotes: line 1 column 2 (char 1)
```
```python
✅ json.loads('{"name": "web-1"}')
```
JSON में **सिर्फ़ double quotes** allowed हैं। (Python dict print करने पर single quotes दिखते हैं, वह JSON **नहीं** है। Real JSON पाने के लिए `json.dumps()` use करें।)

### 2. Trailing comma
```python
❌ json.loads('{"a": 1,}')
```
```
json.decoder.JSONDecodeError: Illegal trailing comma before end of object: line 1 column 8 (char 7)
```
✅ Last comma हटाएँ। Python इसे allow करता है, JSON नहीं।

### 3. पहले से dict पर `loads`
```python
❌ json.loads({"a": 1})
```
```
TypeError: the JSON object must be str, bytes or bytearray, not dict
```
✅ `loads` **text** को dict में बदलता है। अगर आपके पास पहले से dict है, तो उसे सीधे use करें।

### 4. `load` और `loads` को mix करना
```python
❌ json.load('{"a": 1}')
```
```
AttributeError: 'str' object has no attribute 'read'
```
✅ Files के लिए `json.load(file)`, strings के लिए `json.loads(text)`। `s` का मतलब **s**tring है।

### 5. Set (या कोई दूसरा non-JSON type) save करना
```python
❌ json.dumps({"tags": {"prod"}})
```
```
TypeError: Object of type set is not JSON serializable
```
```python
✅ json.dumps({"tags": sorted({"prod"})})     # set को list में बदलें
```
JSON सिर्फ़ dicts, lists, strings, numbers, `true`/`false` और `null` जानता है।

### 6. Number keys text बन जाती हैं 🔴 (कोई error नहीं, keys बदल गईं!)
```python
❌ json.loads(json.dumps({1: "a"}))     # {'1': 'a'}, key अब "1" है, 1 नहीं
```
JSON object keys **हमेशा strings** होती हैं। Round trip के बाद `data[1]` पर `KeyError` आता है। `data["1"]` use करें, या शुरू से ही string keys रखें।

### 7. Loader के बिना `yaml.load`
```python
❌ yaml.load("a: 1")
```
```
TypeError: load() missing 1 required positional argument: 'Loader'
```
```python
✅ yaml.safe_load("a: 1")
```

### 8. YAML में tabs
```yaml
❌ app:
→   name: x        # एक TAB character
```
```
yaml.scanner.ScannerError: while scanning for the next token
found character '\t' that cannot start any token
```
✅ YAML indentation के लिए **सिर्फ़ spaces** allow करता है। VS Code को spaces insert करने के लिए set करें (`.yaml` files के लिए यह default में ऐसा ही करता है)।

### 9. YAML में गलत indentation
```yaml
❌ app:
  name: x
   port: 1         # एक extra space
```
```
yaml.scanner.ScannerError: mapping values are not allowed here
```
✅ Same level की keys **same column** से start होनी चाहिए।

### 10. YAML types guess करता है 🔴 (कोई error नहीं, गलत values!)
```python
❌ yaml.safe_load("country: NO\nversion: 1.10\nenabled: yes")
# {'country': False, 'version': 1.1, 'enabled': True}
```
```yaml
✅ country: "NO"
   version: "1.10"
```
PyYAML एक पुराने YAML rule को follow करता है, जिसमें `yes`, `no`, `on`, `off` (किसी भी case में) booleans बन जाते हैं, और `1.10` एक float (= `1.1`) बन जाता है। **जो values text ही रहनी चाहिए, उन पर quotes लगाएँ**: country codes, version numbers, IDs। यह इतना famous है कि इसका एक name भी है: *"the Norway problem"*।

---

## Quick recap

| Concept | Example |
|---|---|
| Python → JSON text | `json.dumps(data, indent=2)` |
| JSON text → Python | `json.loads(text)` |
| JSON file पढ़ना | `json.load(f)` |
| JSON file लिखना | `json.dump(data, f, indent=2)` |
| Non-English text रखना | `ensure_ascii=False` |
| Nested access | `resp["output"]["message"]["content"][0]["text"]` |
| Safe nested access | `resp.get("usage", {}).get("totalTokens", 0)` |
| Tags list → dict | `{t["Key"]: t["Value"] for t in tags}` |
| YAML पढ़ना | `yaml.safe_load(f)` |
| कई YAML docs | `yaml.safe_load_all(f)` |
| YAML लिखना | `yaml.safe_dump(data, sort_keys=False)` |
| पहला match | `next(d for d in docs if d["kind"] == "Deployment")` |
| JSON Lines | हर line में एक `json.dumps(record)` |

---

## 🏋️ Exercises

हर file `lesson-11-json-yaml` folder के अंदर बनाएँ और run करें। पहले खुद try करें, फिर solution check करें।

### Exercise 1 — Dict से JSON और वापस 🟢 Easy
`ex1_dict_to_json.py` बनाएँ जिसमें यह हो:
```python
server = {"name": "web-1", "region": "ap-south-1", "cpu": 72.5, "running": True, "owner": None}
```
इसे pretty JSON की तरह print करें, वापस convert करके check करें कि same है, फिर `output/server.json` में save करें:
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

### Exercise 2 — Price catalog पढ़ना 🟢 Easy
`ex2_read_prices.py` बनाएँ। `sample_data/prices.json` load करें और print करें:
```
Types in catalog : 5
Cheapest         : t3.micro ($7.59/month)
Most expensive   : c5.xlarge ($124.10/month)
With 8 GB RAM    : ['m5.large', 'c5.xlarge']
```
💡 File की `hours_per_month` value use करें, code में type किया हुआ number नहीं।

✅ Solution: [`solutions/ex2_read_prices.py`](solutions/ex2_read_prices.py)

### Exercise 3 — EC2 inventory report 🟡 Medium
`ex3_ec2_report.py` बनाएँ। `sample_data/ec2_instances.json` (AWS जिस shape में देता है) पढ़ें और table print करें। `Name` tag न हो तो `<no name>` use करें, और state के हिसाब से instances count करें:
```
Instance ID          Name        Type       State    AZ
i-0a1b2c3d4e5f60001  web-1       t3.medium  running  ap-south-1a
i-0a1b2c3d4e5f60002  web-2       t3.medium  stopped  ap-south-1b
i-0a1b2c3d4e5f60003  <no name>   m5.large   running  ap-south-1a
By state: {'running': 2, 'stopped': 1}
```
✅ Solution: [`solutions/ex3_ec2_report.py`](solutions/ex3_ec2_report.py)

### Exercise 4 — Kubernetes manifest checker 🟡 Medium
`ex4_k8s_checker.py` बनाएँ। `sample_data/deployment.yaml` पढ़ें और हर Deployment के हर container के लिए report करें:
- `latest` (या missing) image tag
- missing memory limit
- missing CPU limit

Print करें:
```
Deployment payments-api (3 replicas)
  api          OK
  log-shipper  image tag is 'latest' (not pinned); no memory limit; no CPU limit
Problems found: 3
```
✅ Solution: [`solutions/ex4_k8s_checker.py`](solutions/ex4_k8s_checker.py)

### Exercise 5 — AI answer से structured output parse करना 🔴 Hard
AI models अक्सर JSON को markdown code block में wrap करते हैं और उसके around sentences add करते हैं। इस AI answer के साथ `ex5_ai_structured_output.py` बनाएँ:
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
1. `extract_json(text)` लिखें जो पहले `{` से last `}` तक का part लेकर parse करे
2. Check करें कि `service`, `severity`, `summary` और `actions` सारी keys मौजूद हैं (set use करें)
3. Incident print करें और उसे `output/incidents.jsonl` में append करें

```
Service : auth-service
Severity: MEDIUM
Summary : Repeated database timeouts during login
  1. check database connections
  2. increase timeout to 60 s
Saved to incidents.jsonl
```
💡 `text.find("{")` पहली position देता है, `text.rfind("}")` last वाली।

✅ Solution: [`solutions/ex5_ai_structured_output.py`](solutions/ex5_ai_structured_output.py)

---

➡️ **Next:** Lesson 12 — Error handling: ऐसी scripts जो crash न हों
