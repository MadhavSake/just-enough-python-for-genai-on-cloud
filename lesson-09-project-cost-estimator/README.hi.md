# Lesson 09 — Project #1: Cloud Cost Estimator CLI

🌐 [English](README.md) | **हिंदी**

🎯 **Interview prep:** इस project के [Interview questions और answers](interview-questions.hi.md)

अब Lessons 01–08 का सब कुछ use करके एक **real program** बनाने का time है। आप एक command-line tool (**CLI**) बनाएँगे, जिसमें user cloud servers चुनता है, storage add करता है, और budget check के साथ monthly cost report पाता है। Cloud engineers हर project से पहले ऐसा ही quick estimate बनाते हैं।

> ⚠️ इस project में prices **सीखने के लिए examples** हैं, real-time cloud prices नहीं। Real prices region और time के साथ बदलती हैं, इसलिए हमेशा provider का pricing page check करें।

## आप क्या practice करेंगे

| Lesson | किसके लिए use हुआ |
|---|---|
| 02 Variables और f-strings | prices, totals, formatted money (`:,.2f`) |
| 03 Strings | `strip()` और `lower()` से input clean करना |
| 04 Lists | cart: `append`, `pop`, `enumerate` |
| 05 if / else | menu choices, budget alert levels |
| 06 Loops | menu loop, "valid होने तक पूछते रहो" loops |
| 07 Dictionaries | price catalog, cart का हर item |
| 08 Functions | input helpers, calculations, screens, `main()` |
| **New** | `input()`, `if __name__ == "__main__":`, `assert` |

## Files: step by step बनाएँ

| # | Step | File |
|---|---|---|
| 1 | User से input लेना (**new**) | [`01_input_basics.py`](01_input_basics.py) |
| 2 | Step 1: price catalog | [`02_step1_catalog.py`](02_step1_catalog.py) |
| 3 | Step 2: reusable input helpers | [`03_step2_input_helpers.py`](03_step2_input_helpers.py) |
| 4 | Step 3: calculation functions + self-checks | [`04_step3_calculations.py`](04_step3_calculations.py) |
| 5 | **पूरा program** | [`05_cost_estimator.py`](05_cost_estimator.py) |

Files 01, 03 और 05 आपसे answers type करवाती हैं। इन्हें terminal में run करें:
```powershell
python lesson-09-project-cost-estimator\05_cost_estimator.py
```

---

## 1. User से input लेना

▶️ Code: [`01_input_basics.py`](01_input_basics.py) · Run: `python lesson-09-project-cost-estimator\01_input_basics.py`

`input()` एक message दिखाता है, user के type करके **Enter** दबाने तक wait करता है, और जो type किया वह वापस देता है:

```python
name = input("What is your name? ")
print(f"Hello, {name}!")
```

⚠️ **`input()` हमेशा text** (`str`) देता है, भले ही user number type करे। उसे convert करना पड़ता है (Lesson 02):

```python
count_text = input("How many servers? ")    # '3', यह text है!
count = int(count_text)                     # 3, अब number है
```

लेकिन अगर user `abc` type करे तो? `int("abc")` program को crash कर देता है। Safe pattern है **"पूछते रहो" loop** (Lessons 05 + 06):

```python
while True:
    count_text = input("How many servers (whole number)? ").strip()
    if count_text.isdigit() and int(count_text) > 0:
        count = int(count_text)
        break
    print("Please type a whole number greater than 0.")
```

`while True` हमेशा चलता रहता है। बाहर निकलने का एक ही रास्ता `break` है, और वह सिर्फ़ तब होता है जब input valid हो।

Yes/no questions के लिए compare करने से पहले text clean करें:

```python
answer = input("Production? (y/n) ").strip().lower()
is_prod = answer in ("y", "yes")      # "Y", " yes ", "YES"... सब पर काम करता है
```

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** setup scripts जो कुछ खतरनाक करने से पहले पूछती हैं "Which region?" या "Are you sure you want to delete this? (y/n)"
- **GenAI:** terminal में एक simple chatbot: `question = input("You: ")`, उसे AI को भेजो, answer print करो, repeat करो

---

## 2. Step 1: price catalog

▶️ Code: [`02_step1_catalog.py`](02_step1_catalog.py) · Run: `python lesson-09-project-cost-estimator\02_step1_catalog.py`

Catalog एक **dict of dicts** है (Lesson 07)। बाहर की key server type है, और अंदर की dict में उसकी details हैं:

```python
CATALOG = {
    "t3.micro": {"vcpu": 2, "memory_gb": 1, "price_per_hour": 0.0104},
    "m5.large": {"vcpu": 2, "memory_gb": 8, "price_per_hour": 0.096},
    ...
}
CATALOG["m5.large"]["price_per_hour"]    # 0.096
```

`show_catalog()` `enumerate` और f-string padding के साथ इस पर loop चलाकर एक साफ़ table print करता है:

```
#  Type        vCPU   RAM   $/hour
1  t3.micro       2   1GB   0.0104
2  t3.small       2   2GB   0.0208
3  t3.medium      2   4GB   0.0416
4  m5.large       2   8GB   0.0960
5  c5.xlarge      4   8GB   0.1700
```

💡 **Design idea:** सारी prices **एक** जगह पर हैं। नया server type add करने के लिए सिर्फ़ `CATALOG` में एक line add करनी है, बाकी code में कोई change नहीं (Exercise 1 देखें)।

---

## 3. Step 2: reusable input helpers

▶️ Code: [`03_step2_input_helpers.py`](03_step2_input_helpers.py) · Run: `python lesson-09-project-cost-estimator\03_step2_input_helpers.py`

Program कई questions पूछता है। हर बार "पूछते रहो" loop लिखने की जगह हम **दो helper functions** (Lesson 08) लिखते हैं और उन्हें हर जगह reuse करते हैं:

| Function | कब तक पूछता रहता है | Return करता है |
|---|---|---|
| `ask_int(prompt, minimum, maximum)` | जब तक range के अंदर whole number न मिले | `int` |
| `ask_choice(prompt, options)` | जब तक valid option न मिले, **number या name** से | चुना गया option (`str`) |

```python
def ask_int(prompt: str, minimum: int = 1, maximum: int = 1000) -> int:
    while True:
        text = input(prompt).strip()
        if text.isdigit() and minimum <= int(text) <= maximum:
            return int(text)          # return loop को भी end कर देता है
        print(f"  Please type a whole number from {minimum} to {maximum}.")
```

💡 Loop के अंदर `return` loop और function **दोनों** से बाहर निकाल देता है, `break` की ज़रूरत नहीं।

---

## 4. Step 3: calculation functions + self-checks

▶️ Code: [`04_step3_calculations.py`](04_step3_calculations.py) · Run: `python lesson-09-project-cost-estimator\04_step3_calculations.py`

Maths **pure functions** में रहता है: न `input()`, न `print()`। ये सिर्फ़ values लेते हैं और result return करते हैं:

```python
HOURS = {"prod": 730, "dev": 220}       # dev servers सिर्फ़ working hours में चलते हैं

def item_monthly_cost(catalog, item):
    price = catalog[item["type"]]["price_per_hour"]
    return price * item["count"] * HOURS[item["env"]]
```

क्योंकि ये input नहीं माँगते, इसलिए इन्हें **sample data से** एक second में **test** कर सकते हैं:

```python
assert round(item_monthly_cost(CATALOG, cart[0]), 2) == 140.16   # 0.096 × 2 × 730
```

**`assert`** check करता है कि कोई चीज़ `True` है। अगर `False` है, तो program `AssertionError` के साथ रुक जाता है, यानी गलत formula तुरंत पकड़ में आ जाता है। सारे checks pass हों तो कुछ नहीं होता और आपको `All checks passed` दिखता है।

💡 **Design idea:** **logic** (calculations) को **input/output** (questions और printing) से अलग रखें। जो logic typing पर depend नहीं करता, उसे test, reuse और trust करना easy होता है।

---

## 5. पूरा program

▶️ Code: [`05_cost_estimator.py`](05_cost_estimator.py) · Run: `python lesson-09-project-cost-estimator\05_cost_estimator.py`

**File कैसे organised है** (top से bottom):

| Section | इसमें क्या है |
|---|---|
| Settings | `CATALOG`, `HOURS`, `STORAGE_PRICE_PER_GB`, `MENU` (constants) |
| Input helpers | `ask_int()`, `ask_choice()` |
| Calculations | `item_monthly_cost()`, `storage_monthly_cost()`, `total_monthly_cost()` |
| Screens | `show_cart()`, `add_servers()`, `remove_item()`, `show_report()` |
| Main program | `main()`: budget पूछता है, फिर menu loop चलाता है |

`main()` में **menu loop** एक `while True` loop है, जिसमें हर choice के लिए `if` / `elif` है, और "Exit" पर `break`:

```
Menu:
  1. add servers
  2. set storage
  3. view cart
  4. remove an item
  5. cost report
  6. exit
Choose:
```

**एक sample session:** budget `300` → `prod` के लिए `2 x m5.large` add करें → `dev` के लिए `3 x t3.small` add करें → storage `100` GB → cost report:

```
==============================================
           MONTHLY CLOUD COST REPORT
==============================================
  1. 2 x m5.large (prod)      $  140.16/month
  2. 3 x t3.small (dev)       $   13.73/month
     Storage: 100 GB          $    8.00/month
----------------------------------------------
  Monthly total : $    161.89
  Yearly total  : $  1,942.66
  Biggest item  : m5.large (87% of the bill)
  Within budget: 54% of $300
==============================================
```

Report 80% या उससे ज़्यादा पर **"Budget warning"** और 100% से ऊपर **"BUDGET EXCEEDED"** भी दिखाती है। इन्हें देखने के लिए और servers add करके try करें!

**File की last दो lines:**

```python
if __name__ == "__main__":
    main()
```

हर Python file में एक built-in variable `__name__` होता है। जब आप file को सीधे **run** करते हैं, तो इसकी value `"__main__"` होती है, इसलिए `main()` start होता है। जब कोई दूसरी file इसे **import** करती है (imports आप Lesson 13 में सीखेंगे), तो `__name__` file का name होता है, इसलिए `main()` start **नहीं** होता। तब दूसरी file menu खुले बिना functions reuse कर सकती है। हर professional Python script ऐसे ही end होती है।

### 🌍 Real projects में इसका use कहाँ होता है?
- **Cloud:** teams cost estimates, server setup या cleanup tasks के लिए बिल्कुल ऐसे ही छोटे CLIs बनाती हैं। Structure (constants → helpers → logic → screens → `main()`) हर size पर same रहता है
- **GenAI:** terminal chatbot का shape भी यही है: एक `while True` loop, question के लिए `input()`, AI को call करने वाला function, और user के "exit" type करने पर `break`

---

## ⚠️ Common mistakes

### 1. `input()` को convert किए बिना math करना
```python
❌ count = input("How many? ")     # user 2 type करता है
print(count * 0.5)
```
```
TypeError: can't multiply sequence by non-int of type 'float'
```
```python
✅ count = int(input("How many? "))
```

### 2. Check किए बिना convert करना, गलत input पर program crash हो जाता है
```python
❌ count = int(input("How many? "))    # user abc type करता है
```
```
ValueError: invalid literal for int() with base 10: 'abc'
```
✅ `isdigit()` वाला "पूछते रहो" loop use करें (`ask_int()` की तरह)। दूसरा तरीका, `try` / `except`, आप Lesson 12 में सीखेंगे।

### 3. Whole number की जगह decimal
```python
❌ gb = int("3.5")
```
```
ValueError: invalid literal for int() with base 10: '3.5'
```
✅ User को बताएँ कि क्या type करना है ("whole number") और `isdigit()` से check करें, या decimals allowed हों तो `float()` use करें।

### 4. Input clean न करना 🔴 (कोई error नहीं, choice recognise नहीं होती!)
```python
❌ answer = input("Continue? ")     # user " Yes" type करता है
if answer == "yes":                # False!
```
```python
✅ answer = input("Continue? ").strip().lower()
```

### 5. गलत case के साथ catalog key ढूँढना
```python
❌ CATALOG["T3.SMALL"]
```
```
KeyError: 'T3.SMALL'
```
✅ Input को key की तरह use करने से पहले `.lower()` करें, या user को number से चुनने दें, जैसे `ask_choice()` करता है।

### 6. बाहर निकलने के रास्ते के बिना `while True` loop 🔴 (कोई error नहीं, कभी end नहीं होता!)
```python
❌ while True:
    choice = input("Choose: ")
    # कहीं भी break नहीं
```
✅ हमेशा एक "Exit" option रखें जो `break` run करे। अगर अटक जाएँ, तो **Ctrl + C** दबाएँ।

### 7. `if __name__ == "__main__":` भूल जाना 🔴 (कोई error नहीं, बाद में surprise!)
अगर आप guard के बिना top level पर `main()` call करते हैं, तो **जब भी कोई दूसरी file इसे import करेगी**, menu start हो जाएगा। इसे हमेशा guard में wrap करें।

---

## 🏋️ Exercises: project को extend करें

हर exercise एक feature add करती है। Solutions छोटी standalone files हैं जो सिर्फ़ change दिखाती हैं, ताकि आप उसे `05_cost_estimator.py` की अपनी copy में add कर सकें।

### Exercise 1 — New server types 🟢 Easy
Catalog में दो server types add करें: `r5.large` (2 vCPU, 16 GB, `0.126`/hour) और `g4dn.xlarge` (4 vCPU, 16 GB, `0.526`/hour, AI के लिए use होने वाला GPU server)। Estimator run करें और check करें कि ये menu में दिखते हैं। ध्यान दें कि **बाकी code में** कोई change नहीं करना पड़ा।

✅ Solution: [`solutions/ex1_new_instance_type.py`](solutions/ex1_new_instance_type.py)

### Exercise 2 — Daily, monthly और yearly columns 🟢 Easy
`show_cart()` को change करें ताकि हर item की daily (monthly ÷ 30), monthly और yearly cost दिखे:
```
Item                      Daily    Monthly      Yearly
2 x m5.large (prod)        4.67     140.16    1,681.92
3 x t3.small (dev)         0.46      13.73      164.74
```
✅ Solution: [`solutions/ex2_yearly_and_daily.py`](solutions/ex2_yearly_and_daily.py)

### Exercise 3 — Bulk discount 🟡 Medium
Servers पर discount add करें: total **10 या ज़्यादा** servers → 10% off, **20 या ज़्यादा** → 15% off। `discount_rate(total_servers)` लिखें और use करें। 4 × m5.large (prod) + 8 × t3.small (dev) के लिए:
```
Servers in cart : 12
Before discount : $316.93
Discount        : 10%
After discount  : $285.24
```
✅ Solution: [`solutions/ex3_bulk_discount.py`](solutions/ex3_bulk_discount.py)

### Exercise 4 — Region pricing 🟡 Medium
Prices region के हिसाब से अलग होती हैं। `REGION_MULTIPLIER = {"us-east-1": 1.00, "ap-south-1": 1.06, "eu-west-1": 1.10}` (example values) add करें, हर cart item में `"region"` add करें, और cost को multiply करें। फिर 2 × m5.large (prod) के लिए सबसे सस्ता region ढूँढें:
```
us-east-1   $  140.16/month
ap-south-1  $  148.57/month
eu-west-1   $  154.18/month
Cheapest region: us-east-1
```
💡 Hint: `item | {"region": region}` item की एक copy बनाता है जिसमें region add होता है (Lesson 07 का dict merge)।

✅ Solution: [`solutions/ex4_region_pricing.py`](solutions/ex4_region_pricing.py)

### Exercise 5 — AI से cost-saving tips माँगना 🔴 Hard
`build_advice_messages(cart, budget)` लिखें जो cost-saving advice पाने के लिए भेजे जाने वाले **AI chat messages** return करे: एक system message जो exactly 3 specific tips माँगे, और एक user message जिसमें cart और budget का summary हो। 3 × c5.xlarge (prod), 4 × m5.large (dev), 2 × t3.small (prod) और $400 budget के लिए:
```
[system]
You are a cloud cost expert. Give exactly 3 short, specific tips to reduce cost. Mention the server type in each tip.

[user]
Here is my planned cloud setup:
- 3 x c5.xlarge (prod): $372.30/month
- 4 x m5.large (dev): $84.48/month
- 2 x t3.small (prod): $30.37/month
Total: $487.15/month, budget: $400.00/month
How can I save money?
```
💡 ऐसे messages आप Lesson 22 (Amazon Bedrock) में real AI model को भेजेंगे।

✅ Solution: [`solutions/ex5_ai_advice_prompt.py`](solutions/ex5_ai_advice_prompt.py)

---

## 🎉 Phase 1 complete!

अब आप real Python programs लिख सकते हैं: data store और organise करना, decisions लेना, काम repeat करना, code को functions में divide करना, और user से बात करना। अगले phase में आप अपने programs को **real world** से connect करेंगे: files, JSON/YAML configs और web APIs।

➡️ **Next:** Lesson 10 — Files के साथ काम करना
