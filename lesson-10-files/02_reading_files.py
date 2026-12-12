# Lesson 10 - Part 2: Reading files
# Run: python lesson-10-files\02_reading_files.py

from pathlib import Path

DOCS = Path(__file__).parent / "sample_data" / "docs"

# --- read(): the WHOLE file as one string ---
with open(DOCS / "python.txt", "r", encoding="utf-8") as f:
    text = f.read()
print(text)
print("Characters:", len(text))

# --- Loop over the file: one line at a time (best for big files) ---
with open(DOCS / "python.txt", encoding="utf-8") as f:     # "r" is the default mode
    for number, line in enumerate(f, start=1):
        print(f"{number}: {line.strip()}")     # strip() removes the \n at the end

# --- readlines(): all lines as a list (each line still ends with \n) ---
with open(DOCS / "python.txt", encoding="utf-8") as f:
    lines = f.readlines()
print(lines[0])            # note the \n -> an extra empty line is printed
print(repr(lines[0]))      # repr shows the hidden \n

# A clean list of lines without \n:
clean = (DOCS / "python.txt").read_text(encoding="utf-8").splitlines()
print(clean)
