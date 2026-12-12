# Lesson 13 - Exercise 3 solution: Read and validate settings from environment variables
# Run: python lesson-13-modules-pip-venv\solutions\ex3_env_settings.py
#
# Try it in PowerShell with different values:
#   $env:APP_ENV="prod"; $env:REPLICAS="3"; $env:DEBUG="false"; python lesson-13-modules-pip-venv\solutions\ex3_env_settings.py
#   Remove-Item Env:APP_ENV, Env:REPLICAS, Env:DEBUG      <- reset

import os

VALID_ENVS = ("dev", "staging", "prod")

env = os.getenv("APP_ENV", "dev").strip().lower()
replicas_text = os.getenv("REPLICAS", "1")
debug = os.getenv("DEBUG", "false").strip().lower() in ("1", "true", "yes", "on")

errors = []
if env not in VALID_ENVS:
    errors.append(f"APP_ENV must be one of {VALID_ENVS}")
try:
    replicas = int(replicas_text)
    if replicas < 1:
        errors.append("REPLICAS must be at least 1")
except ValueError:
    errors.append(f"REPLICAS must be a whole number, got {replicas_text!r}")

if errors:
    print("Invalid settings:")
    for e in errors:
        print("  -", e)
else:
    print(f"APP_ENV  : {env}")
    print(f"REPLICAS : {replicas}")
    print(f"DEBUG    : {debug}")
