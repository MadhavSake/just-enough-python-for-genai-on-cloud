# Lesson 13 - Part 4: Which Python am I using, and which packages are installed?
# Run: python lesson-13-modules-pip-venv\04_check_environment.py

import sys
from importlib import metadata     # reads information about installed packages

print("Python version:", sys.version.split()[0])
print("Python program:", sys.executable)

# Inside a virtual environment, sys.prefix points to the venv folder
in_venv = sys.prefix != sys.base_prefix
print("Inside a virtual environment:", in_venv)
if not in_venv:
    print("  Tip: create one with  python -m venv .venv  (see the README)")

# Check the packages this course uses
NEEDED = {
    "pyyaml": "Lesson 11 (YAML)",
    "python-dotenv": "Lesson 13 (.env files)",
    "requests": "Lesson 14 (web APIs)",
    "boto3": "Lessons 17+ (AWS)",
}
print("\nPackages:")
missing = []
for package, used_in in NEEDED.items():
    try:
        version = metadata.version(package)
        print(f"  OK       {package:<14} {version:<9} {used_in}")
    except metadata.PackageNotFoundError:
        print(f"  MISSING  {package:<14} {'-':<9} {used_in}")
        missing.append(package)

if missing:
    print(f"\nInstall the missing ones with:\n  pip install {' '.join(missing)}")
else:
    print("\nAll set!")
