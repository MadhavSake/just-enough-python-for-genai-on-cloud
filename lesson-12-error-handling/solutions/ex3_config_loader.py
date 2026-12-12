# Lesson 12 - Exercise 3 solution: Config loader with clear errors
# Run: python lesson-12-error-handling\solutions\ex3_config_loader.py

import json
from pathlib import Path

DATA = Path(__file__).parent.parent / "sample_data"
REQUIRED = ("app", "region", "replicas")

class ConfigError(Exception):
    """Raised when a config can't be used."""

def load_config(path: Path) -> dict:
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        raise ConfigError(f"{path.name}: file not found")
    try:
        config = json.loads(text)
    except json.JSONDecodeError as error:
        raise ConfigError(f"{path.name}: invalid JSON on line {error.lineno}")
    missing = [key for key in REQUIRED if key not in config]
    if missing:
        raise ConfigError(f"{path.name}: missing {missing}")
    return config

for name in ["good_config.json", "missing.json", "broken_config.json"]:
    try:
        config = load_config(DATA / name)
        print(f"OK     {name}: {config['app']} x{config['replicas']} in {config['region']}")
    except ConfigError as error:
        print(f"ERROR  {error}")
