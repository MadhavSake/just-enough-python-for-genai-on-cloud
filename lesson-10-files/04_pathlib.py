# Lesson 10 - Part 4: pathlib - working with paths and folders
# Run: python lesson-10-files\04_pathlib.py

from pathlib import Path

# Path(__file__) = this script. .parent = the folder it's in.
HERE = Path(__file__).parent
print("This script's folder:", HERE.name)
print("Current working folder:", Path.cwd().name)    # where you ran python FROM

# Join paths with / (works on Windows, Mac and Linux - no backslash problems)
log_path = HERE / "sample_data" / "app.log"
print(log_path.name)        # app.log      (file name)
print(log_path.stem)        # app          (name without the extension)
print(log_path.suffix)      # .log         (the extension)
print(log_path.exists())    # True
print(log_path.is_file())   # True

# Create folders (parents=True also creates missing parent folders)
reports = HERE / "output" / "reports" / "2026"
reports.mkdir(parents=True, exist_ok=True)

# Quick read / write without open()
note = reports / "note.txt"
note.write_text("Quarterly report goes here\n", encoding="utf-8")
print(note.read_text(encoding="utf-8").strip())

# List files with glob ("*" means "anything")
for doc in sorted((HERE / "sample_data" / "docs").glob("*.txt")):
    size = doc.stat().st_size                 # size in bytes
    print(f"{doc.name:<16} {size:>4} bytes")

# Find files in all sub-folders with rglob
all_txt = list((HERE / "sample_data").rglob("*.txt"))
print("Total .txt files inside sample_data:", len(all_txt))
