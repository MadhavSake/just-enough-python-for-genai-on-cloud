# Lesson 15 — Interview Questions और Answers

🌐 [English](interview-questions.md) | **हिंदी** · ⬅️ [Lesson पर वापस](README.hi.md)

Levels: 🟢 Basic · 🟡 Intermediate · 🔴 Tricky

---

### 1. Class और object में क्या फ़र्क है? 🟢

<details>
<summary>👀 Answer देखें</summary>

**Class** एक blueprint है; **object** (instance) उससे बनी असली चीज़ है, जिसका अपना data होता है। `Server` class है; `web = Server("web-1", 45)` object है। एक class से कई objects बन सकते हैं।

</details>

---

### 2. Attribute और method में क्या फ़र्क है? 🟢

<details>
<summary>👀 Answer देखें</summary>

**Attribute** object पर stored data है, बिना brackets के access होता है (`response.status_code`)। **Method** object का function है, brackets के साथ call होता है (`response.json()`)।

</details>

---

### 3. `__init__` क्या करता है? क्या यह constructor है? 🟢

<details>
<summary>👀 Answer देखें</summary>

`__init__` object बनते ही (`Server(...)`) automatically run होता है और उसका starting data set करता है (`self.name = name`)। आम तौर पर इसे constructor कहते हैं; technically object उससे पहले `__new__` बनाता है, और `__init__` उसे *initialise* करता है। इसे `None` return करना होता है।

</details>

---

### 4. `self` क्या है? 🟢

<details>
<summary>👀 Answer देखें</summary>

`self` वो object है जिस पर method काम कर रहा है। `web.status()` और `Server.status(web)` same हैं — dot से पहले वाला object Python first argument बनाकर pass करता है। `self` सिर्फ़ naming convention है, पर हमेशा यही use करो।

</details>

---

### 5. Method definition में `self` भूल गए तो कौन सा error आता है? 🟡

<details>
<summary>👀 Answer देखें</summary>

`TypeError: Server.is_busy() takes 0 positional arguments but 1 was given` — Python फिर भी object pass करता है, पर method में उसे लेने के लिए parameter नहीं है।

</details>

---

### 6. Class attribute और instance attribute में क्या फ़र्क है? 🟡

<details>
<summary>👀 Answer देखें</summary>

**Class attribute** class body में define होता है और सारे objects में shared होता है (`HOURS_PER_MONTH = 730`)। **Instance attribute** `self` पर set होता है (आम तौर पर `__init__` में) और एक ही object का होता है। Constants के लिए class attributes; हर object का data `self` पर।

</details>

---

### 7. Class attribute के रूप में `tags = []` bug क्यों है? 🔴

<details>
<summary>👀 Answer देखें</summary>

List **एक ही** है, जो हर object में shared है, इसलिए `a.tags.append("prod")` `b.tags` में भी दिखता है। `__init__` में हर object के लिए नई list बनाओ (`self.tags = []`), या dataclass में `field(default_factory=list)` use करो।

</details>

---

### 8. `__str__` और `__repr__` क्या हैं? 🟢

<details>
<summary>👀 Answer देखें</summary>

Special methods जो object को text में बदलते हैं। `__str__` friendly version है जो `print()` और f-strings use करते हैं; `__repr__` developer version है (REPL में और lists के अंदर दिखता है), ideally ऐसा जो object फिर से बनाने वाले code जैसा दिखे। इनके बिना `<__main__.Server object at 0x...>` दिखता है।

</details>

---

### 9. "Dunder" methods क्या हैं? Examples दो। 🟡

<details>
<summary>👀 Answer देखें</summary>

**D**ouble **under**scores वाले methods, जो objects को Python के built-in syntax के साथ चलने देते हैं: `__init__` (बनाना), `__str__` (`print`), `__len__` (`len()`), `__eq__` (`==`)। आप इन्हें define करते हो; Python इन्हें call करता है।

</details>

---

### 10. Inheritance क्या है? 🟢

<details>
<summary>👀 Answer देखें</summary>

Existing class से नई class बनाना: `class VirtualMachine(CloudResource):`। Child को parent के सारे attributes और methods मिलते हैं, और वो नए add कर सकती है या existing override कर सकती है। यह **"is a"** relationship है — VirtualMachine एक CloudResource *है*।

</details>

---

### 11. `super().__init__()` क्या करता है, और भूल गए तो क्या होगा? 🟡

<details>
<summary>👀 Answer देखें</summary>

यह parent class का `__init__` run करता है, ताकि parent अपने attributes set कर सके। Child अपना `__init__` define करे और इसे भूल जाए, तो वो attributes कभी set नहीं होते: `AttributeError: 'VM' object has no attribute 'name'`।

</details>

---

### 12. Method overriding क्या है? Polymorphism क्या है? 🟡

<details>
<summary>👀 Answer देखें</summary>

**Overriding**: child parent वाले same name का method define करके उसे replace करती है (`VirtualMachine` में `monthly_cost()`)। **Polymorphism**: अलग-अलग classes same method call का अपने तरीके से जवाब देती हैं, इसलिए एक ही loop `for r in resources: r.monthly_cost()` VMs, buckets और load balancers सब पर चलता है।

</details>

---

### 13. `isinstance(x, C)` vs `type(x) is C` — कौन सा use करें? 🟡

<details>
<summary>👀 Answer देखें</summary>

आम तौर पर `isinstance` सही है: यह subclasses के लिए भी `True` होता है (`isinstance(vm, CloudResource)` → `True`)। `type(x) is C` सिर्फ़ exact class check करता है, inheritance ignore करता है।

</details>

---

### 14. Custom exceptions `Exception` से inherit क्यों करते हैं? 🟡

<details>
<summary>👀 Answer देखें</summary>

ताकि वो बाकी errors जैसे behave करें: raise हो सकें, message रख सकें, और `except ConfigError` या broader `except Exception` से catch हो सकें। Libraries भी यही करती हैं — जैसे `botocore.exceptions.ClientError` और `requests.exceptions.HTTPError` एक exception hierarchy की classes हैं।

</details>

---

### 15. Dataclass क्या है और कब use करेंगे? 🟢

<details>
<summary>👀 Answer देखें</summary>

`@dataclass` decorator वाली class, जो typed fields से `__init__`, `__repr__` और `__eq__` खुद बना देती है। ऐसी classes के लिए जो मुख्य रूप से **data hold** करती हैं: messages, configs, API results। `asdict()` इसे dict में बदल देता है, JSON के लिए ready।

</details>

---

### 16. Dataclass में list default के लिए `field(default_factory=list)` क्यों ज़रूरी है? 🔴

<details>
<summary>👀 Answer देखें</summary>

`tags: list = []` एक ही list सारे objects में share करती (mutable-default trap), इसलिए dataclasses इसे `ValueError: mutable default <class 'list'> for field tags is not allowed: use default_factory` से मना कर देती हैं। `default_factory=list` हर object के लिए `list()` call करके नई list बनाता है।

</details>

---

### 17. Decorator क्या है? 🟡

<details>
<summary>👀 Answer देखें</summary>

Function या class के ऊपर `@` से शुरू होने वाली line, जो उसमें extra behaviour जोड़ती है। `@dataclass` class में generated methods add करता है; आगे FastAPI में `@app.get("/")` दिखेगा, जो function को web route के रूप में register करता है।

</details>

---

### 18. `_add()` जैसे leading underscore का क्या मतलब है? 🟡

<details>
<summary>👀 Answer देखें</summary>

एक **convention**: "internal है — public interface का हिस्सा नहीं, बाहर से call मत करो"। Python access block नहीं करता; यह दूसरे developers के लिए signal है। कई SDKs में `_private` helpers होते हैं जिन पर rely नहीं करना चाहिए।

</details>

---

### 19. `client = boto3.client("s3"); client.list_buckets()` में हर part OOP terms में समझाओ। 🟡

<details>
<summary>👀 Answer देखें</summary>

`boto3.client("s3")` एक factory function है जो **object बनाकर return करता है** (S3 client, एक generated class का instance)। `client` वो variable है जो उस object को hold करता है। `list_buckets()` उस पर एक **method** है — यह `self` के ज़रिए client की stored settings (region, credentials) use करता है और dict return करता है।

</details>

---

### 20. SDKs plain functions की जगह long-lived client object क्यों use करते हैं? 🔴

<details>
<summary>👀 Answer देखें</summary>

Object वो **state** रखता है जो हर call को चाहिए — credentials, region, retry settings, timeouts और open HTTP connections का pool। इसे एक बार बनाओ और reuse करो (Lesson 14 के `requests.Session` जैसे); हर call के लिए नया client बनाना slow है और setup repeat करता है।

</details>

---

### 21. Class कब NOT लिखनी चाहिए? 🔴

<details>
<summary>👀 Answer देखें</summary>

जब function और dict काफ़ी हों। अगर "class" में सिर्फ़ `__init__` और एक method है, तो plain function आम तौर पर simpler है। Class तब लिखो जब data और उस पर actions साथ belong करें और आप कई objects बनाएँगे या calls के बीच state रखेंगे — जैसे history रखने वाला `ChatSession`।

</details>
