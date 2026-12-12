# Lesson 12 — Error Handling: ऐसी scripts जो crash न हों

🌐 [English](README.md) | **हिंदी**

🎯 **Interview prep:** इस lesson के [Interview questions और answers](interview-questions.hi.md)

Real world में चीज़ें बार-बार गलत होती हैं: file missing है, user `abc` type करता है, network चला जाता है, cloud API timeout हो जाती है, या AI model ऐसा text return करता है जो valid JSON नहीं है। अब तक इनमें से कोई भी चीज़ आपके program को **crash** कर देती थी। इस lesson में आप problems को **expect** करना और उन्हें **handle** करना सीखेंगे। यही फ़र्क है उस script में जो आपके laptop पर चलती है, और उस script में जिस पर production में trust किया जा सके।

हर topic की अपनी अलग file है। इन्हें order में एक-एक करके run करें:

| # | Topic | File |
|---|---|---|
| 1 | Exceptions क्या हैं? | [`01_what_are_exceptions.py`](01_what_are_exceptions.py) |
| 2 | `try` / `except` | [`02_try_except.py`](02_try_except.py) |
| 3 | `else` और `finally` | [`03_else_finally.py`](03_else_finally.py) |
| 4 | अपने errors raise करना | [`04_raising_errors.py`](04_raising_errors.py) |
| 5 | Backoff के साथ retry | [`05_retry_pattern.py`](05_retry_pattern.py) |
| 6 | File और JSON errors handle करना | [`06_safe_file_and_json.py`](06_safe_file_and_json.py) |
| 7 | Real-world example | [`07_real_world_example.py`](07_real_world_example.py) |

[`sample_data/`](sample_data/) में **sample data**: `good_config.json` और `broken_config.json` (trailing comma वाली JSON file)।

```powershell
python lesson-12-error-handling\01_what_are_exceptions.py
```

---

## 1. Exceptions क्या हैं?

▶️ Code: [`01_what_are_exceptions.py`](01_what_are_exceptions.py) · Run: `python lesson-12-error-handling\01_what_are_exceptions.py`

जब **program run होते समय** कुछ गलत होता है, तो Python **exception raise** करता है। कोई इसे handle न करे, तो program रुक जाता है और एक **traceback** print करता है। इनमें से ज़्यादातर आप पहले ही देख चुके हैं:

| Exception | कब होता है | Example |
|---|---|---|
| `ValueError` | type सही, value गलत | `int("abc")` |
| `TypeError` | operation के लिए गलत type | `"5" + 1` |
| `ZeroDivisionError` | zero से divide करना | `10 / 0` |
| `IndexError` | list की position exist नहीं करती | `["a"][5]` |
| `KeyError` | dict की key exist नहीं करती | `{"a": 1}["b"]` |
| `FileNotFoundError` | file exist नहीं करती | `open("missing.txt")` |
| `NameError` | variable कभी बना ही नहीं | `print(undefined_name)` |
| `TimeoutError`, `ConnectionError` | network problems | slow या unreachable API को call करना |

**Traceback कैसे पढ़ें**: हमेशा **last line** से start करें:

```
Traceback (most recent call last):
  File "app.py", line 12, in <module>       ← कहाँ: file और line number
    total = price + tax                     ← वह line जो fail हुई
TypeError: can only concatenate str ...     ← क्या गलत हुआ, यह पहले पढ़ें!
```

💡 **Syntax errors** (missing colon, गलत indentation) अलग हैं: Python इन्हें कुछ भी run करने से **पहले** ढूँढ लेता है, इसलिए `try` / `except` इन्हें catch नहीं कर सकता। इन्हें code ठीक करके fix करते हैं।

---

## 2. `try` / `except`

▶️ Code: [`02_try_except.py`](02_try_except.py) · Run: `python lesson-12-error-handling\02_try_except.py`

Risky code को `try` में रखें। Exception आए तो Python crash होने की **जगह** matching `except` पर चला जाता है:

```python
try:
    number = int(text)
    print("Converted:", number)
except ValueError:
    print(f"'{text}' is not a whole number")

print("The program keeps running!")
```

`as error` से exception object मिलता है, ताकि आप उसका message दिखा सकें:
```python
except ZeroDivisionError as error:
    print("Problem:", error)        # division by zero
```

**अलग problems, अलग handling**: हर type के लिए एक `except` add करें:
```python
try:
    return int(config["port"])
except KeyError:
    return 8080              # port missing
except ValueError:
    return 8080              # port number नहीं है
```

**कई types को same तरीके से handle करना**: उन्हें tuple में रखें:
```python
except (ValueError, TypeError):
```

💡 **`try` / `except` vs `isdigit()`:** `float("-3")` और `float("1e3")` काम करते हैं, लेकिन `"-3".isdigit()` `False` है। `try` के अंदर convert करके `ValueError` catch करना अक्सर पहले check करने से ज़्यादा simple और सही होता है। Python programmers इसे कहते हैं *"it's easier to ask forgiveness than permission"*।

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** ऐसी settings पढ़ना जो missing या गलत format में हो सकती हैं; ऐसी APIs से बात करना जो fail हो सकती हैं
- **GenAI:** AI के answer (`"8"`, `"eight"`, `"8/10"`...) को बिना crash हुए number में convert करना

---

## 3. `else` और `finally`

▶️ Code: [`03_else_finally.py`](03_else_finally.py) · Run: `python lesson-12-error-handling\03_else_finally.py`

| Block | कब run होता है |
|---|---|
| `try` | हमेशा (सबसे पहले) |
| `except` | सिर्फ़ तब जब exception आया हो |
| `else` | सिर्फ़ तब जब **कोई** exception नहीं आया |
| `finally` | **हमेशा**, error हो या न हो, cleanup के लिए |

```python
try:
    replicas = int(text)
except ValueError:
    print("not a whole number")
else:
    print(f"OK, {replicas} replicas")
finally:
    print("done checking")
```

`finally` उन चीज़ों के लिए है जो **हर हाल में** होनी चाहिए: connection close करना, lock release करना, temporary file delete करना।

💡 Lesson 10 का `with open(...)` एक built-in `try` / `finally` है। इसीलिए यह error आने पर भी file हमेशा close कर देता है।

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** database connections हमेशा close करना, temporary files हमेशा हटाना, resource हमेशा unlock करना, भले ही deployment step fail हो जाए

---

## 4. अपने errors raise करना

▶️ Code: [`04_raising_errors.py`](04_raising_errors.py) · Run: `python lesson-12-error-handling\04_raising_errors.py`

`raise` function को रोक देता है और उसे call करने वाले को error भेजता है। इसे तब use करें जब आपके function को ऐसा input मिले जिसके साथ वह काम नहीं कर सकता (यह वही `raise` है जो आपने Lesson 08 में देखा था):

```python
def monthly_cost(price_per_hour, count):
    if price_per_hour < 0:
        raise ValueError(f"price cannot be negative: {price_per_hour}")
    return price_per_hour * count * 730
```

**Caller** decide करता है कि इसके साथ क्या करना है:
```python
try:
    monthly_cost(-0.1, 2)
except ValueError as error:
    print("Rejected:", error)
```

**अपना exception type** errors को clear बनाता है और उन्हें अलग से catch करना easy करता है। यह एक छोटी सी class है (classes Lesson 15 में आएँगी, अभी के लिए इस pattern को copy करें):
```python
class ConfigError(Exception):
    """Raised when a config is invalid."""

raise ConfigError("missing required key 'env'")
```

`except` के अंदर plain `raise` से **re-raise** करें: problem का कुछ हिस्सा handle करें (जैसे log करना), फिर same error को caller तक आगे भेज दें।

💡 **`print` की जगह raise क्यों?** जो function error print करके `None` return करता है, वह problem छुपा देता है। Caller गलत data के साथ आगे बढ़ सकता है। Raise करने से caller को उसे handle करना ही पड़ता है।

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** config invalid हो तो deployment तुरंत रोकना, साफ़ message के साथ जो बताए कि exactly क्या गलत है
- **GenAI:** AI के answer में fields missing हों तो `InvalidAnswerError` raise करना, ताकि caller retry या fallback कर सके

---

## 5. Backoff के साथ retry

▶️ Code: [`05_retry_pattern.py`](05_retry_pattern.py) · Run: `python lesson-12-error-handling\05_retry_pattern.py`

Cloud services और AI models की calls कभी-कभी थोड़ी देर के लिए fail होती हैं: timeout, connection drop, या "too many requests"। Standard fix: **थोड़ा wait करके फिर try करें**, और हर बार **ज़्यादा** wait करें (**exponential backoff**):

```python
import time

delay = 0.1
for attempt in range(1, MAX_ATTEMPTS + 1):
    try:
        answer = flaky_api_call()
        break                                   # success: retry बंद करो
    except (TimeoutError, ConnectionError) as error:
        print(f"Attempt {attempt} failed, waiting {delay:.1f}s")
        time.sleep(delay)                       # program को pause करो
        delay *= 2                              # 0.1 → 0.2 → 0.4 ...
else:
    print("All attempts failed")
```

```
Attempt 1: TimeoutError (timed out), waiting 0.1s
Attempt 2: ConnectionError (connection reset), waiting 0.2s
Attempt 3: success -> OK: 3 buckets
```

💡 `import time` Python के built-in time tools load करता है; `time.sleep(seconds)` program को pause करता है। Fake `flaky_api_call()` इस तरह planned है कि दो बार fail हो और फिर काम करे, इसलिए हर बार same output दिखता है।

⚠️ **सिर्फ़ वही errors retry करें जो अपने आप ठीक हो सकते हैं** (timeouts, network problems, rate limits)। गलत password या invalid input को कभी retry न करें, वह हर बार fail होगा।

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** AWS और Google Cloud दोनों exponential backoff के साथ retries recommend करते हैं; उनके SDKs (boto3, google-cloud) कई calls के लिए यह अपने आप करते हैं
- **GenAI:** बहुत ज़्यादा requests भेजने पर AI APIs "rate limit" errors देती हैं। Backoff के साथ retry करना इसका standard fix है

---

## 6. File और JSON errors handle करना

▶️ Code: [`06_safe_file_and_json.py`](06_safe_file_and_json.py) · Run: `python lesson-12-error-handling\06_safe_file_and_json.py`

अब आप Lessons 10 और 11 की problems fix कर सकते हैं:

```python
def load_config(path):
    try:
        with open(path, encoding="utf-8") as f:
            return DEFAULTS | json.load(f)
    except FileNotFoundError:
        print(f"{path.name}: not found, using defaults")
    except json.JSONDecodeError as error:
        print(f"{path.name}: invalid JSON at line {error.lineno}, column {error.colno}")
    return DEFAULTS.copy()
```

```
broken_config.json: invalid JSON at line 3, column 25 (Illegal trailing comma before end of object)
```

`json.JSONDecodeError` बताता है कि problem **exactly कहाँ** है (`error.lineno`, `error.colno`, `error.msg`)। Config file broken हो तो यह बहुत काम आता है।

यही pattern उस AI को handle करता है जो JSON की जगह plain text में answer देता है:
```python
try:
    data = json.loads(ai_text)
except json.JSONDecodeError:
    print("Not JSON, asking the AI again")
```

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** ऐसी script जो config file missing होने पर safe defaults से start हो, और file broken होने पर साफ़ explain करे
- **GenAI:** उस (common) case को handle करना जहाँ AI का "JSON" answer valid JSON नहीं होता

---

## 7. Real-world example: AI calls का robust batch

▶️ Code: [`07_real_world_example.py`](07_real_world_example.py) · Run: `python lesson-12-error-handling\07_real_world_example.py`

Script एक **fake AI service** को 5 questions भेजती है, जो अलग-अलग तरीकों से fail होने के लिए planned है। Real AI apps के सामने बिल्कुल यही problems आती हैं:

| Question | Fake AI क्या करता है | Script इसे कैसे handle करती है |
|---|---|---|
| CPU high | एक बार timeout, फिर answer | retry करती है और succeed होती है |
| Disk full | सही answer देता है | OK |
| Login failed | JSON की जगह plain text में answer | `InvalidAnswerError` → log |
| Latency high | JSON में `"fix"` key missing | `InvalidAnswerError` → log |
| Pod down | हर बार connection fail | 3 tries के बाद हार मान लेती है → log |

```
Q: Why is CPU high?
    retry 1 after TimeoutError
    OK -> traffic spike / add replicas
Q: Why is the disk full?
    OK -> old logs / rotate logs
Q: Why did login fail?
    FAILED (not JSON: 'I think it might be the database...')
Q: Why is latency high?
    FAILED (missing keys: ['fix'])
Q: Why is the pod down?
    retry 1 after ConnectionError
    retry 2 after ConnectionError
    FAILED (network)

Succeeded: 2 | Failed: 3 (details in ai_errors.jsonl)
```

**Key design ideas:**
1. सिर्फ़ network errors को **retry** करें (`ask_with_retry`)
2. Answer को **validate** करें और clear custom error raise करें (`parse_answer`)
3. **एक failure कभी पूरे batch को नहीं रोकता**: हर question का अपना `try` है, और failures को बाद में देखने के लिए JSON Lines file में save किया जाता है

💡 `fake_ai_call()` को समझने की ज़रूरत नहीं है, यह सिर्फ़ planned results वापस देता है। Lesson 22 में इसकी जगह real Amazon Bedrock call आएगी, और बाकी code same रहेगा।

---

## ⚠️ Common mistakes

### 1. गलत exception type catch करना
```python
❌ try:
    int("abc")
except IndexError:
    print("caught")
```
```
ValueError: invalid literal for int() with base 10: 'abc'
```
✅ वह type catch करें जो actually आता है। Code को एक बार `try` के बिना run करें और traceback की last line पढ़कर पता करें।

### 2. Bare `except:` 🔴 (कोई error नहीं, real problems छुप जाती हैं!)
```python
❌ try:
    deploy()
except:
    print("something went wrong")
```
```python
✅ except (TimeoutError, ConnectionError) as error:
    print(f"Network problem: {error}")
```
Bare `except:` **सब कुछ** catch कर लेता है: typos (`NameError`), bugs, यहाँ तक कि **Ctrl + C** दबाना भी। आपको कभी पता नहीं चलेगा कि असल में क्या गलत हुआ। जो exception types आप expect करते हैं, उनके नाम हमेशा लिखें।

### 3. `except: pass`, errors निगल जाना 🔴 (कोई error नहीं, silent failure!)
```python
❌ try:
    total = int("abc")
except ValueError:
    pass
print(total)
```
```
NameError: name 'total' is not defined
```
`pass` problem को छुपा देता है, और वह बाद में असली वजह से दूर कहीं जाकर फटती है। कम से कम error को **print या log** करें, या `except` block में कोई sensible default set करें।

### 4. Specific से पहले general `except` 🔴 (कोई error नहीं, गलत handler!)
```python
❌ try:
    int("abc")
except Exception:
    print("general")       # यह हमेशा पहले run होता है...
except ValueError:
    print("specific")      # ...इसलिए यहाँ कभी नहीं पहुँचते
```
✅ **Specific** exceptions पहले रखें, general वाले आख़िर में।

### 5. `except` या `finally` के बिना `try`
```python
❌ try:
    x = 1
print("hi")
```
```
SyntaxError: expected 'except' or 'finally' block
```

### 6. String raise करना
```python
❌ raise "something went wrong"
```
```
TypeError: exceptions must derive from BaseException
```
```python
✅ raise ValueError("something went wrong")
```

### 7. बहुत बड़ा `try` block 🔴 (कोई error नहीं, confusing behaviour!)
```python
❌ try:
    config = load_config()
    servers = get_servers(config)
    report = build_report(servers)
    send_email(report)
except KeyError:
    print("missing key")       # 4 में से कौन सी line fail हुई?
```
✅ `try` blocks **छोटे** रखें। सिर्फ़ उन्हीं line(s) को wrap करें जिनसे वह error आ सकता है जिसे आप handle कर रहे हैं।

### 8. ऐसे errors retry करना जो कभी succeed नहीं हो सकते 🔴 (कोई error नहीं, time और पैसा बर्बाद!)
✅ `TimeoutError`, `ConnectionError` और rate-limit errors retry करें। `ValueError`, गलत credentials या "not found" retry न करें, वे हर बार fail होंगे, और AI APIs में हर attempt के पैसे लग सकते हैं।

---

## Quick recap

| Concept | Example |
|---|---|
| Error catch करना | `try: ... except ValueError: ...` |
| Message लेना | `except ValueError as error: print(error)` |
| कई types | `except (TimeoutError, ConnectionError):` |
| कोई error नहीं आया | `else:` |
| हमेशा run (cleanup) | `finally:` |
| Error raise करना | `raise ValueError("clear message")` |
| अपना type | `class ConfigError(Exception): ...` |
| Re-raise | `except ...: log(); raise` |
| Wait करना | `import time` → `time.sleep(0.5)` |
| Backoff के साथ retry | loop + `try` + `time.sleep(delay)` + `delay *= 2` |
| Broken JSON | `except json.JSONDecodeError as e: e.lineno` |
| Missing file | `except FileNotFoundError:` |

---

## 🏋️ Exercises

हर file `lesson-12-error-handling` folder के अंदर बनाएँ और run करें। पहले खुद try करें, फिर solution check करें।

### Exercise 1 — Safe divide 🟢 Easy
`ex1_safe_divide.py` बनाएँ जिसमें `safe_divide(a, b)` हो जो `a / b` return करे, या `ZeroDivisionError` और `TypeError` पर message print करके `None` return करे। इसे test करें:
```
safe_divide(10, 4) = 2.5
  cannot divide 5 by zero
safe_divide(5, 0) = None
  cannot divide '10' by 2
safe_divide('10', 2) = None
safe_divide(7.5, 2.5) = 3.0
```
✅ Solution: [`solutions/ex1_safe_divide.py`](solutions/ex1_safe_divide.py)

### Exercise 2 — `try` / `except` से numbers parse करना 🟢 Easy
`ex2_parse_numbers.py` बनाएँ जिसमें `values = ["12.5", "-3", "1e3", "abc", "", "0.75", " 42 "]` हो। हर value को `float()` से convert करें, numbers और rejected values collect करें, और compare करें कि `isdigit()` क्या accept करता:
```
Numbers  : [12.5, -3.0, 1000.0, 0.75, 42.0]
Rejected : ['abc', '']
Total    : 1052.25
isdigit() would only accept: []
```
💡 ध्यान दें कि `float(" 42 ")` काम करता है, यह spaces ignore कर देता है, लेकिन `" 42 ".isdigit()` `False` है।

✅ Solution: [`solutions/ex2_parse_numbers.py`](solutions/ex2_parse_numbers.py)

### Exercise 3 — साफ़ errors वाला config loader 🟡 Medium
`ex3_config_loader.py` बनाएँ। एक `ConfigError` exception और `load_config(path)` लिखें, जो file missing होने, JSON invalid होने, या कोई required key (`app`, `region`, `replicas`) missing होने पर clear message के साथ `ConfigError` raise करे। इसे `sample_data/` की `good_config.json`, `missing.json` और `broken_config.json` पर test करें:
```
OK     good_config.json: payments-api x3 in ap-south-1
ERROR  missing.json: file not found
ERROR  broken_config.json: invalid JSON on line 3
```
✅ Solution: [`solutions/ex3_config_loader.py`](solutions/ex3_config_loader.py)

### Exercise 4 — Reusable retry function 🟡 Medium
`ex4_retry_with_backoff.py` बनाएँ जिसमें `retry(func, attempts=4, base_delay=0.05)` हो, जो `func()` call करे, और `TimeoutError` या `ConnectionError` पर wait करके फिर try करे, हर बार delay double करते हुए। Last attempt के बाद यह error को **re-raise** करे। इसे एक fake service से test करें जो दो बार fail होती है, और एक से जो हमेशा fail होती है:
```
Service A (fails 2 times):
  attempt 1 failed (TimeoutError), retrying in 0.05s
  attempt 2 failed (TimeoutError), retrying in 0.10s
  result: deployed
Service B (fails 10 times):
  attempt 1 failed (TimeoutError), retrying in 0.05s
  attempt 2 failed (TimeoutError), retrying in 0.10s
  attempt 3 failed (TimeoutError), retrying in 0.20s
  gave up after 4 attempts
```
💡 Solution में एक helper `make_flaky()` है जो fake services बनाता है। यह अंदर से कैसे काम करता है, यह समझने की ज़रूरत नहीं, बस अपने `retry()` को test करने के लिए इसे use करें।

✅ Solution: [`solutions/ex4_retry_with_backoff.py`](solutions/ex4_retry_with_backoff.py)

### Exercise 5 — AI answers के batch को validate करना 🔴 Hard
`ex5_batch_ai_processor.py` बनाएँ। एक AI से support tickets को `ticket`, `category` और `priority` (`low`, `medium` या `high`) keys वाले JSON में classify करने को कहा गया था। `validate(raw)` लिखें जो custom `AnswerError` raise करे, जब answer JSON न हो, JSON object न हो, keys missing हों, या priority invalid हो। सारे answers **बिना crash हुए** process करें, rejected answers को `output/rejected_answers.jsonl` में save करें, और print करें:
```python
ai_answers = [
    '{"ticket": 101, "category": "billing", "priority": "high"}',
    '{"ticket": 102, "category": "login"}',
    'Sure! Here is the JSON you wanted',
    '{"ticket": 103, "category": "network", "priority": "urgent"}',
    '["not", "an", "object"]',
    '{"ticket": 104, "category": "storage", "priority": "low"}',
]
```
```
Valid   : 2 -> tickets [101, 104]
Rejected: 4
  #2: missing ['priority']
  #3: not valid JSON
  #4: bad priority 'urgent'
  #5: JSON is not an object
```
💡 `isinstance(data, dict)` check करता है कि parse हुआ JSON एक object (dict) है, list नहीं।

✅ Solution: [`solutions/ex5_batch_ai_processor.py`](solutions/ex5_batch_ai_processor.py)

---

➡️ **Next:** Lesson 13 — Modules, `pip` और virtual environments: boto3 जैसी libraries use करना
