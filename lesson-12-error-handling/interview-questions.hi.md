# Lesson 12 — Interview Questions और Answers

🌐 [English](interview-questions.md) | **हिंदी** · ⬅️ [Lesson पर वापस](README.hi.md)

Levels: 🟢 Basic · 🟡 Intermediate · 🔴 Tricky

---

### 1. Exception क्या है? 🟢

<details>
<summary>👀 Answer देखें</summary>

एक event जो **program run होते समय** होता है और normal execution रोक देता है, जैसे zero से divide करना या missing file open करना। Handle न हो तो program रुक जाता है और traceback print करता है।

</details>

---

### 2. Syntax error और exception में क्या difference है? 🟢

<details>
<summary>👀 Answer देखें</summary>

- **Syntax error** program run होने से **पहले** मिल जाता है (missing colon, गलत indentation)। Code ठीक होने तक कुछ भी run नहीं होता। `try`/`except` इसे catch नहीं कर सकता।
- **Exception** execution के **दौरान** होता है (`ValueError`, `KeyError`...) और इसे `try`/`except` से handle कर सकते हैं।

</details>

---

### 3. `try` / `except` / `else` / `finally` कैसे काम करता है? 🟢

<details>
<summary>👀 Answer देखें</summary>

- `try`: वह code जो fail हो सकता है
- `except`: सिर्फ़ तब run होता है जब matching exception आए
- `else`: सिर्फ़ तब run होता है जब **कोई** exception न आए
- `finally`: **हमेशा** run होता है, cleanup के लिए

</details>

---

### 4. Bare `except:` को bad practice क्यों माना जाता है? 🟡

<details>
<summary>👀 Answer देखें</summary>

यह **हर** exception catch कर लेता है, programming bugs (`NameError`, `TypeError`), `KeyboardInterrupt` (Ctrl + C) और `SystemExit` समेत। Real problems छुप जाती हैं और debug करना बहुत मुश्किल हो जाता है। इसकी जगह specific exceptions catch करें; अगर सच में सब कुछ catch करना ज़रूरी हो, तो `except Exception as e:` use करें और उसे **log** करें।

</details>

---

### 5. `except Exception` और bare `except` में क्या difference है? 🔴

<details>
<summary>👀 Answer देखें</summary>

`except Exception` normal errors catch करता है, लेकिन `KeyboardInterrupt`, `SystemExit` या `GeneratorExit` **नहीं** (ये `BaseException` से inherit करते हैं, `Exception` से नहीं)। Bare `except:` इन सबको catch कर लेता है, इसलिए Ctrl + C से भी program नहीं रुकता।

</details>

---

### 6. क्या `except` blocks का order matter करता है? 🟡

<details>
<summary>👀 Answer देखें</summary>

हाँ। Python **पहला** matching block use करता है। `ValueError` भी एक तरह का `Exception` है, इसलिए अगर `except Exception` पहले है तो `except ValueError` तक कभी पहुँचा ही नहीं जाता। हमेशा **सबसे specific से सबसे general** के order में रखें।

</details>

---

### 7. Exception raise कैसे करते हैं? 🟢

<details>
<summary>👀 Answer देखें</summary>

```python
raise ValueError("price cannot be negative")
```
Exception **object** (या class) raise करना ज़रूरी है, plain string नहीं।

</details>

---

### 8. Custom exception कैसे बनाते हैं? क्यों बनाएँ? 🟡

<details>
<summary>👀 Answer देखें</summary>

```python
class ConfigError(Exception):
    """Raised when a config is invalid."""
```
Custom exceptions errors को **meaningful** बनाते हैं (`ConfigError`, `ValueError` से ज़्यादा बताता है), और callers को **आपके** errors को Python के built-in errors से अलग catch करने देते हैं।

</details>

---

### 9. `except` block के अंदर plain `raise` क्या करता है? 🟡

<details>
<summary>👀 Answer देखें</summary>

यह same exception को उसके original traceback के साथ **re-raise** करता है। तब useful है जब आप log या cleanup करना चाहते हैं, लेकिन caller को फिर भी बताना चाहते हैं कि कुछ fail हुआ।

</details>

---

### 10. Exception chaining (`raise ... from ...`) क्या है? 🔴

<details>
<summary>👀 Answer देखें</summary>

`except` के अंदर new exception raise करने पर Python दोनों दिखाता है: *"During handling of the above exception, another exception occurred"*। Link को explicit बनाने के लिए `from` use करें, या original को छुपाने के लिए `from None`:
```python
except json.JSONDecodeError as error:
    raise ConfigError("invalid config file") from error
```

</details>

---

### 11. "EAFP" vs "LBYL" क्या है? 🔴

<details>
<summary>👀 Answer देखें</summary>

- **LBYL**, *Look Before You Leap*: पहले check करो (`if text.isdigit(): int(text)`)
- **EAFP**, *Easier to Ask Forgiveness than Permission*: सीधे try करो, और exception handle करो (`try: int(text) except ValueError: ...`)

Python style आम तौर पर **EAFP** को prefer करता है: यह अक्सर छोटा होता है, ज़्यादा cases handle करता है (`"-3"`, `"1e3"`), और race conditions से बचाता है (जैसे `exists()` check और `open()` के बीच file delete हो जाना)।

</details>

---

### 12. `finally` कब use करना चाहिए? 🟢

<details>
<summary>👀 Answer देखें</summary>

ऐसे cleanup के लिए जो **हमेशा** होना चाहिए: connections close करना, locks release करना, temporary files delete करना। (`with` statements files और कई दूसरे resources के लिए यह अपने आप करते हैं।)

</details>

---

### 13. Exponential backoff क्या है? 🟡

<details>
<summary>👀 Answer देखें</summary>

Retry की ऐसी strategy जिसमें हर failure के बाद wait time **double** हो जाता है (1 s, 2 s, 4 s...)। इससे overloaded या flaky service को लगातार hit करने की जगह recover होने का time मिलता है। अक्सर थोड़ा **random "jitter"** भी add करते हैं, ताकि बहुत सारे clients exactly एक ही moment पर retry न करें।

</details>

---

### 14. कौन से errors retry करने चाहिए, और कौन से नहीं? 🟡

<details>
<summary>👀 Answer देखें</summary>

- **Retry करें:** temporary problems: timeouts, connection errors, rate limits (HTTP 429), "service unavailable" (HTTP 503)
- **Retry न करें:** permanent problems: invalid input (`ValueError`), गलत credentials (HTTP 401/403), "not found" (HTTP 404)

</details>

---

### 15. `except ValueError: pass` में क्या गलत है? 🟡

<details>
<summary>👀 Answer देखें</summary>

यह error को चुपचाप **निगल** जाता है। Program ऐसे चलता रहता है जैसे कुछ हुआ ही नहीं, अक्सर missing या गलत data के साथ, और failure बाद में कहीं और दिखती है। कम से कम error को log करें या कोई sensible default set करें।

</details>

---

### 16. कैसे पता करें कि कौन सा exception type catch करना है? 🟢

<details>
<summary>👀 Answer देखें</summary>

Code को `try` के बिना run करें और **traceback की last line** पढ़ें। उसमें exception type का name होता है, जैसे `ValueError: invalid literal for int()...`।

</details>

---

## 🌍 Real-world scenario questions

### 17. आपकी script एक cloud API call करती है जो कभी-कभी timeout होती है। इसे reliable कैसे बनाएँगे? 🟡

<details>
<summary>👀 Answer देखें</summary>

Call को exponential backoff वाले retry loop में wrap करें, सिर्फ़ **temporary** errors (`TimeoutError`, `ConnectionError`, rate limits) catch करें, और attempts की **maximum** limit रखें। Last attempt के बाद re-raise करें या साफ़ failure report करें। (boto3 जैसे कई SDKs कुछ calls को पहले से ही retry करते हैं, अपना retry add करने से पहले check करें।)

</details>

### 18. आप loop में 1,000 AI requests process करते हैं, और एक खराब answer सब कुछ crash कर देता है। Fix कैसे करेंगे? 🟡

<details>
<summary>👀 Answer देखें</summary>

Loop के **अंदर** हर item के around `try`/`except` रखें, specific errors catch करें (network, invalid JSON, missing keys), failure को record करें (जैसे JSON Lines file में) और अगले item के साथ **continue** करें। आख़िर में summary report करें।

</details>

### 19. AI से JSON माँगा गया है, लेकिन कभी-कभी वह plain text return करता है। इसे कैसे handle करेंगे? 🟡

<details>
<summary>👀 Answer देखें</summary>

```python
try:
    data = json.loads(answer)
except json.JSONDecodeError:
    # ज़्यादा strict prompt के साथ retry करें, या fallback करें, या log करके skip करें
```
फिर data use करने से पहले keys और values validate करें।

</details>

### 20. Library function को error message print करना चाहिए या exception raise करना चाहिए? 🔴

<details>
<summary>👀 Answer देखें</summary>

**Raise** करना चाहिए। Function को नहीं पता कि उसे कैसे use किया जा रहा है: CLI में, web API में, या scheduled job में। Raise करने से **caller** decide कर सकता है कि message दिखाना है, retry करना है, log करना है, या रुकना है। Print करने से failure उस code से छुप जाती है जिसने function call किया।

</details>

### 21. Production में config file missing है। App को crash होना चाहिए या defaults use करने चाहिए? 🔴

<details>
<summary>👀 Answer देखें</summary>

यह setting पर depend करता है:
- **Optional** settings (log level, page size) → safe defaults use करें और warning log करें
- **Required** settings (database host, API key) → startup पर ही clear error message के साथ **fail fast** करें

गलत database address या बिना credentials के start होने से बाद में कहीं ज़्यादा confusing failures होती हैं।

</details>
