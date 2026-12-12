# Lesson 10 - Part 1: Writing files
# Run: python lesson-10-files\01_writing_files.py

from pathlib import Path   # a built-in tool for file paths (explained in Part 4)

# The folder this script is in, plus an "output" folder inside it.
OUTPUT = Path(__file__).parent / "output"
OUTPUT.mkdir(exist_ok=True)          # create the folder if it doesn't exist

# open(path, "w") opens a file for WRITING. "w" creates the file, or EMPTIES it if it exists.
# "with" closes the file automatically when the block ends - always use it.
with open(OUTPUT / "hello.txt", "w", encoding="utf-8") as f:
    f.write("Hello from Python!\n")      # \n = new line. write() does NOT add it for you.
    f.write("This is line 2.\n")

print("Wrote hello.txt")

# Write many lines from a list
servers = ["web-1", "web-2", "db-1"]
with open(OUTPUT / "servers.txt", "w", encoding="utf-8") as f:
    for server in servers:
        f.write(f"{server}\n")

print("Wrote servers.txt with", len(servers), "lines")

# write() only accepts text, so convert numbers first
cpu = 87.5
with open(OUTPUT / "metrics.txt", "w", encoding="utf-8") as f:
    f.write(f"cpu={cpu}\n")              # an f-string turns the number into text

print(f"Files are in the '{OUTPUT.name}' folder next to this script")
