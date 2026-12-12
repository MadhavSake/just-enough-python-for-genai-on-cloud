# Lesson 13 - Part 5: Environment variables and .env files
# Run: python lesson-13-modules-pip-venv\05_env_variables.py

import os
from pathlib import Path

# Environment variables are settings that live OUTSIDE your code, in the system
# or the terminal session. Cloud platforms (Docker, Kubernetes, Lambda, CI)
# all pass settings and secrets to your app this way.

# Read one with os.getenv(name, default). It returns text (str) or the default.
app_env = os.getenv("APP_ENV", "dev")
print("APP_ENV =", app_env)

# Values are ALWAYS text - convert them yourself
replicas = int(os.getenv("REPLICAS", "1"))
print("REPLICAS + 1 =", replicas + 1)

# Booleans need care: the text "false" is a non-empty string, so it's truthy!
debug_text = os.getenv("DEBUG", "false")
debug = debug_text.strip().lower() in ("1", "true", "yes", "on")
print(f"DEBUG text={debug_text!r} -> {debug}")

# os.environ works like a dict. ["NAME"] raises KeyError if it's missing.
print("PATH is set:", "PATH" in os.environ)

# --- .env files: keep local settings and secrets in a file next to your code ---
# python-dotenv reads KEY=VALUE lines from .env into os.environ.
HERE = Path(__file__).parent
try:
    from dotenv import load_dotenv
except ImportError:
    print("\npython-dotenv is not installed. Run:  pip install python-dotenv")
else:
    env_file = HERE / ".env"
    source = env_file if env_file.exists() else HERE / ".env.example"
    load_dotenv(source)
    print(f"\nLoaded settings from {source.name}")
    print("AI_MODEL       =", os.getenv("AI_MODEL"))
    print("AI_TEMPERATURE =", float(os.getenv("AI_TEMPERATURE", "0.7")))
    key = os.getenv("AI_API_KEY", "")
    print("AI_API_KEY     =", "*" * (len(key) - 4) + key[-4:])   # never print a full secret
