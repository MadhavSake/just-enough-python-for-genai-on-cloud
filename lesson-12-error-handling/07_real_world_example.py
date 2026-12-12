# Lesson 12 - Part 7: Real-world example - a robust batch of AI calls
# Run: python lesson-12-error-handling\07_real_world_example.py

import json
import time
from pathlib import Path

OUTPUT = Path(__file__).parent / "output"
OUTPUT.mkdir(exist_ok=True)
ERROR_LOG = OUTPUT / "ai_errors.jsonl"
MAX_ATTEMPTS = 3

class InvalidAnswerError(Exception):
    """The AI replied, but the answer can't be used."""

# ---- A fake AI service (no internet needed). Each question has planned outcomes. ----
PLANNED = {
    "Why is CPU high?":       [TimeoutError("timed out"), '{"cause": "traffic spike", "fix": "add replicas"}'],
    "Why is the disk full?":  ['{"cause": "old logs", "fix": "rotate logs"}'],
    "Why did login fail?":    ["I think it might be the database..."],            # not JSON
    "Why is latency high?":   ['{"cause": "slow queries"}'],                       # missing "fix"
    "Why is the pod down?":   [ConnectionError("reset")] * 3,                      # never works
}

def fake_ai_call(question: str) -> str:
    outcome = PLANNED[question].pop(0) if len(PLANNED[question]) > 1 else PLANNED[question][0]
    if isinstance(outcome, Exception):
        raise outcome
    return outcome

# ---- Our robust helpers ----
def ask_with_retry(question: str) -> str:
    delay = 0.05
    for attempt in range(1, MAX_ATTEMPTS + 1):
        try:
            return fake_ai_call(question)
        except (TimeoutError, ConnectionError) as error:
            if attempt == MAX_ATTEMPTS:
                raise                                   # give up: let the caller know
            print(f"    retry {attempt} after {type(error).__name__}")
            time.sleep(delay)
            delay *= 2

def parse_answer(text: str) -> dict:
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        raise InvalidAnswerError(f"not JSON: {text[:35]!r}")
    missing = {"cause", "fix"} - set(data)
    if missing:
        raise InvalidAnswerError(f"missing keys: {sorted(missing)}")
    return data

# ---- Process every question; one failure must not stop the others ----
results, failures = [], []
for question in PLANNED:
    print(f"Q: {question}")
    try:
        answer = parse_answer(ask_with_retry(question))
    except (TimeoutError, ConnectionError) as error:
        failures.append({"question": question, "error": f"network: {type(error).__name__}"})
        print("    FAILED (network)")
    except InvalidAnswerError as error:
        failures.append({"question": question, "error": str(error)})
        print(f"    FAILED ({error})")
    else:
        results.append(answer)
        print(f"    OK -> {answer['cause']} / {answer['fix']}")

with open(ERROR_LOG, "w", encoding="utf-8") as f:
    for item in failures:
        f.write(json.dumps(item) + "\n")

print(f"\nSucceeded: {len(results)} | Failed: {len(failures)} (details in {ERROR_LOG.name})")
