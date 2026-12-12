# Lesson 11 - Exercise 5 solution: Parse structured output from an AI answer
# Run: python lesson-11-json-yaml\solutions\ex5_ai_structured_output.py

import json
from pathlib import Path

OUTPUT = Path(__file__).parent.parent / "output"
OUTPUT.mkdir(exist_ok=True)
REQUIRED = {"service", "severity", "summary", "actions"}

# AI models often wrap JSON in a markdown code block and add text around it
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

def extract_json(text: str) -> dict:
    """Take the part between the first { and the last } and parse it."""
    start = text.find("{")
    end = text.rfind("}")
    return json.loads(text[start:end + 1])

incident = extract_json(ai_answer)
missing = REQUIRED - set(incident)
if missing:
    print("AI answer is missing:", sorted(missing))
else:
    print(f"Service : {incident['service']}")
    print(f"Severity: {incident['severity'].upper()}")
    print(f"Summary : {incident['summary']}")
    for i, action in enumerate(incident["actions"], start=1):
        print(f"  {i}. {action}")
    with open(OUTPUT / "incidents.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(incident) + "\n")
    print("Saved to incidents.jsonl")
