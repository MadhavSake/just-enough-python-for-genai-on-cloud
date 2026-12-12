# Lesson 11 — Interview Questions & Answers

🌐 **English** | [हिंदी](interview-questions.hi.md) · ⬅️ [Back to lesson](README.md)

Levels: 🟢 Basic · 🟡 Intermediate · 🔴 Tricky

---

### 1. What is JSON? Why is it so widely used? 🟢

<details>
<summary>👀 Show answer</summary>

JSON (JavaScript Object Notation) is a lightweight **text format** for structured data: objects (`{}`), arrays (`[]`), strings, numbers, booleans and `null`. It's human-readable, language-independent, and supported by every programming language — so it's the standard format for web APIs, cloud services and AI model requests/responses.

</details>

---

### 2. What is the difference between `json.load`, `json.loads`, `json.dump` and `json.dumps`? 🟢

<details>
<summary>👀 Show answer</summary>

| Function | From | To |
|---|---|---|
| `json.loads(text)` | JSON **string** | Python object |
| `json.load(file)` | JSON **file** | Python object |
| `json.dumps(obj)` | Python object | JSON **string** |
| `json.dump(obj, file)` | Python object | JSON **file** |

The `s` stands for **string**.

</details>

---

### 3. How do Python types map to JSON? 🟢

<details>
<summary>👀 Show answer</summary>

`dict` ↔ object, `list`/`tuple` ↔ array, `str` ↔ string, `int`/`float` ↔ number, `True`/`False` ↔ `true`/`false`, `None` ↔ `null`. A tuple becomes an array, so it comes back as a **list**.

</details>

---

### 4. Is a printed Python dict valid JSON? 🟡

<details>
<summary>👀 Show answer</summary>

No. `print({"a": True})` shows `{'a': True}` — single quotes and `True` are not valid JSON. Use `json.dumps()` to produce real JSON: `{"a": true}`.

</details>

---

### 5. Which Python types can't be converted to JSON directly? 🟡

<details>
<summary>👀 Show answer</summary>

Sets, `datetime` objects, custom class objects, bytes, and more — they raise `TypeError: Object of type ... is not JSON serializable`. Convert them first (`list(my_set)`, `dt.isoformat()`), or pass `default=str` to `json.dumps` to turn unknown types into strings.

</details>

---

### 6. What happens to integer dictionary keys in JSON? 🔴

<details>
<summary>👀 Show answer</summary>

They become **strings**, because JSON object keys must be strings. `json.loads(json.dumps({1: "a"}))` returns `{'1': 'a'}`.

</details>

---

### 7. What do `indent` and `ensure_ascii` do in `json.dumps`? 🟢

<details>
<summary>👀 Show answer</summary>

- `indent=2` pretty-prints with line breaks and indentation (easier for humans; slightly bigger)
- `ensure_ascii=False` keeps non-English characters (Hindi, emoji) readable instead of escaping them as `\uXXXX`

</details>

---

### 8. How do you safely read a deeply nested value that might be missing? 🟡

<details>
<summary>👀 Show answer</summary>

Chain `get()` with empty-dict defaults:
```python
tokens = response.get("usage", {}).get("totalTokens", 0)
```
For lists, check the length first (or handle `IndexError` with `try`/`except`, Lesson 12).

</details>

---

### 9. What is JSON Lines (`.jsonl`)? When is it useful? 🟡

<details>
<summary>👀 Show answer</summary>

A file with **one complete JSON object per line**. You can **append** records without rewriting the file, and read huge files line by line. It's common for logs, event streams, chat history and AI training/evaluation datasets.

</details>

---

### 10. What is YAML? How is it different from JSON? 🟢

<details>
<summary>👀 Show answer</summary>

YAML is a human-friendly data format that uses **indentation** instead of brackets, allows **comments**, and usually doesn't need quotes. It's mainly used for **config files** written by people (Kubernetes, CI pipelines, Ansible). JSON is mainly used for **data exchange** between programs. Valid JSON is also (almost always) valid YAML.

</details>

---

### 11. Why use `yaml.safe_load` instead of `yaml.load`? 🔴

<details>
<summary>👀 Show answer</summary>

`yaml.load` with an unsafe loader can create arbitrary Python objects — a malicious YAML file could make your program **run code**. `safe_load` only creates basic types (dicts, lists, strings, numbers, booleans, `None`). Always use `safe_load` for files you didn't write.

</details>

---

### 12. How do you read a YAML file with several documents? 🟢

<details>
<summary>👀 Show answer</summary>

Documents are separated by `---`. Use `yaml.safe_load_all(f)`, which returns each document one by one:
```python
docs = list(yaml.safe_load_all(f))
```

</details>

---

### 13. What is "the Norway problem" in YAML? 🔴

<details>
<summary>👀 Show answer</summary>

In YAML 1.1 (which PyYAML follows), unquoted `yes`, `no`, `on`, `off` become booleans — so the country code `NO` (Norway) becomes `False`. Similarly, `1.10` becomes the float `1.1`. Fix: **quote** values that must stay text: `country: "NO"`, `version: "1.10"`.

</details>

---

### 14. Can YAML files use tabs for indentation? 🟢

<details>
<summary>👀 Show answer</summary>

No — only **spaces**. A tab raises `yaml.scanner.ScannerError: ... found character '\t' that cannot start any token`.

</details>

---

### 15. What is "structured output" from an AI model? 🟡

<details>
<summary>👀 Show answer</summary>

Asking the model to reply in a fixed format — usually JSON with specific keys — so your code can use the answer directly. The reply is still **text**, so you parse it with `json.loads()` and validate the keys before using it, because models can sometimes return extra text or invalid JSON.

</details>

---

## 🌍 Real-world scenario questions

### 16. An AWS response gives tags as `[{"Key": "Name", "Value": "web-1"}, ...]`. How do you get the Name tag? 🟡

<details>
<summary>👀 Show answer</summary>

Turn the list into a dict with a dict comprehension, then use `get()` for a safe default:
```python
tags = {t["Key"]: t["Value"] for t in instance.get("Tags", [])}
name = tags.get("Name", "<no name>")
```

</details>

### 17. How do you get the answer text from an Amazon Bedrock Converse response? 🟡

<details>
<summary>👀 Show answer</summary>

```python
text = response["output"]["message"]["content"][0]["text"]
```
Read it left to right: output → message → content list → first block → text.

</details>

### 18. An AI returns JSON wrapped in a markdown code block with extra sentences. How do you parse it? 🔴

<details>
<summary>👀 Show answer</summary>

Extract the JSON part — for example from the first `{` to the last `}` — then parse it and validate:
```python
start, end = text.find("{"), text.rfind("}")
data = json.loads(text[start:end + 1])
```
Then check the required keys exist (e.g. with a set difference) before trusting it. (In Lesson 12 you'll catch `json.JSONDecodeError` in case the AI returns invalid JSON.)

</details>

### 19. How would you check all Kubernetes manifests in a repo for missing resource limits? 🟡

<details>
<summary>👀 Show answer</summary>

1. Find files: `Path("k8s").rglob("*.yaml")`
2. Load every document: `yaml.safe_load_all(f)`
3. For each `Deployment`, loop over `spec.template.spec.containers`
4. Report containers where `resources.limits` is missing

Run it in CI so the check happens on every pull request.

</details>

### 20. Your config has `version: 1.10` but the app reads `1.1`. Why, and how do you fix it? 🟡

<details>
<summary>👀 Show answer</summary>

YAML parsed `1.10` as a **float**, and floats drop trailing zeros. Quote it so it stays text: `version: "1.10"`.

</details>
