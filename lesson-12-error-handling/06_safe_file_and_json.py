# Lesson 12 - Part 6: Handling file and JSON errors
# Run: python lesson-12-error-handling\06_safe_file_and_json.py

import json
from pathlib import Path

DATA = Path(__file__).parent / "sample_data"
DEFAULTS = {"app": "unknown", "region": "ap-south-1", "replicas": 1}

def load_config(path: Path) -> dict:
    """Load a JSON config. Fall back to defaults if the file is missing or broken."""
    try:
        with open(path, encoding="utf-8") as f:
            return DEFAULTS | json.load(f)
    except FileNotFoundError:
        print(f"  {path.name}: not found, using defaults")
    except json.JSONDecodeError as error:
        print(f"  {path.name}: invalid JSON at line {error.lineno}, column {error.colno} ({error.msg})")
    return DEFAULTS.copy()

for name in ["good_config.json", "missing_config.json", "broken_config.json"]:
    print(name)
    print("  ->", load_config(DATA / name))

# Fixing Lesson 11: an AI answer that is NOT valid JSON
ai_answers = ['{"severity": "high"}', "Sorry, I can't answer that.", '{"severity": }']
for text in ai_answers:
    try:
        data = json.loads(text)
        print("Parsed:", data)
    except json.JSONDecodeError:
        print(f"Not JSON, asking the AI again: {text[:30]!r}")
