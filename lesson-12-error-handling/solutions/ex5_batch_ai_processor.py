# Lesson 12 - Exercise 5 solution: Validate a batch of AI answers without crashing
# Run: python lesson-12-error-handling\solutions\ex5_batch_ai_processor.py

import json
from pathlib import Path

OUTPUT = Path(__file__).parent.parent / "output"
OUTPUT.mkdir(exist_ok=True)
REQUIRED = {"ticket", "category", "priority"}
VALID_PRIORITIES = {"low", "medium", "high"}

class AnswerError(Exception):
    """An AI answer that can't be used."""

def validate(raw: str) -> dict:
    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        raise AnswerError("not valid JSON")
    if not isinstance(data, dict):
        raise AnswerError("JSON is not an object")
    missing = REQUIRED - set(data)
    if missing:
        raise AnswerError(f"missing {sorted(missing)}")
    if data["priority"] not in VALID_PRIORITIES:
        raise AnswerError(f"bad priority {data['priority']!r}")
    return data

ai_answers = [
    '{"ticket": 101, "category": "billing", "priority": "high"}',
    '{"ticket": 102, "category": "login"}',
    'Sure! Here is the JSON you wanted',
    '{"ticket": 103, "category": "network", "priority": "urgent"}',
    '["not", "an", "object"]',
    '{"ticket": 104, "category": "storage", "priority": "low"}',
]

good, bad = [], []
for i, raw in enumerate(ai_answers, start=1):
    try:
        good.append(validate(raw))
    except AnswerError as error:
        bad.append({"answer_no": i, "error": str(error), "raw": raw})

with open(OUTPUT / "rejected_answers.jsonl", "w", encoding="utf-8") as f:
    for item in bad:
        f.write(json.dumps(item) + "\n")

print(f"Valid   : {len(good)} -> tickets {[d['ticket'] for d in good]}")
print(f"Rejected: {len(bad)}")
for item in bad:
    print(f"  #{item['answer_no']}: {item['error']}")
