# Lesson 13 - Part 1: Importing modules from the standard library
# Run: python lesson-13-modules-pip-venv\01_importing_modules.py

# A module is a Python file full of ready-made code. Python ships with hundreds
# of them (the "standard library"). You've already used json, csv, time and pathlib.

# --- Style 1: import the whole module, use module.name ---
import math
print(math.ceil(7 / 3))                 # 3 -> round UP: servers needed for 7 apps, 3 per server
print(math.sqrt(16))                    # 4.0

# --- Style 2: import only what you need ---
from datetime import date, timedelta
today = date(2026, 12, 12)              # a fixed date so the output is always the same
renewal = today + timedelta(days=30)
print(f"Certificate renews on {renewal} ({(renewal - today).days} days)")

# --- Style 3: give it a short nickname with "as" ---
import statistics as stats
latencies = [120, 135, 98, 410, 125]
print(f"Average: {stats.mean(latencies):.1f} ms | Median: {stats.median(latencies)} ms")

# --- A few more useful standard-library modules ---
import random
random.seed(42)                         # same "random" results every run (good for demos/tests)
print("Picked region:", random.choice(["ap-south-1", "us-east-1", "eu-west-1"]))

import platform
import sys
print(f"Python {platform.python_version()} on {platform.system()}")
print("Running from:", sys.executable)  # which python.exe is running this file

# Explore a module: dir() lists its names, help() shows its documentation
print([name for name in dir(math) if not name.startswith("_")][:8])
