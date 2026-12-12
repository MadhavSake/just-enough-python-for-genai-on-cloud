# Lesson 10 - Exercise 1 solution: Write and read notes
# Run: python lesson-10-files\solutions\ex1_write_notes.py

from pathlib import Path

OUTPUT = Path(__file__).parent.parent / "output"     # lesson-10-files/output
OUTPUT.mkdir(exist_ok=True)
notes_file = OUTPUT / "notes.txt"

notes = ["Learn file handling", "Practice with CSV", "Build the log analyzer"]
with open(notes_file, "w", encoding="utf-8") as f:
    for note in notes:
        f.write(note + "\n")

with open(notes_file, encoding="utf-8") as f:
    for number, line in enumerate(f, start=1):
        print(f"{number}. {line.strip()}")
