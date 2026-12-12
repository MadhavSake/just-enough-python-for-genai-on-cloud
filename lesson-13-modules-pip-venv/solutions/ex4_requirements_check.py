# Lesson 13 - Exercise 4 solution: Check requirements.txt against installed packages
# Run: python lesson-13-modules-pip-venv\solutions\ex4_requirements_check.py

from importlib import metadata
from pathlib import Path

req_file = Path(__file__).parent.parent / "requirements.txt"

installed, missing = 0, []
for line in req_file.read_text(encoding="utf-8").splitlines():
    line = line.strip()
    if not line or line.startswith("#"):
        continue                                   # skip comments and empty lines
    name = line.split(">=")[0].split("==")[0].strip()
    try:
        version = metadata.version(name)
        print(f"OK       {name:<14} installed {version}   (wanted {line})")
        installed += 1
    except metadata.PackageNotFoundError:
        print(f"MISSING  {name:<14}                    (wanted {line})")
        missing.append(name)

print(f"\n{installed} installed, {len(missing)} missing")
if missing:
    print("Fix with: pip install -r requirements.txt")
