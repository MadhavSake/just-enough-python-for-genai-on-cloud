# Lesson 10 - Part 3: File modes - write, append, exclusive create
# Run: python lesson-10-files\03_file_modes.py

from pathlib import Path

OUTPUT = Path(__file__).parent / "output"
OUTPUT.mkdir(exist_ok=True)
log_file = OUTPUT / "events.log"

# "w" = write: starts with an EMPTY file every time
with open(log_file, "w", encoding="utf-8") as f:
    f.write("deploy started\n")

# "a" = append: adds to the END, keeps what's already there
with open(log_file, "a", encoding="utf-8") as f:
    f.write("deploy finished\n")
with open(log_file, "a", encoding="utf-8") as f:
    f.write("health check OK\n")

print(log_file.read_text(encoding="utf-8"))

# writelines() writes a list of strings (you add the \n yourself)
lines = ["web-1 OK\n", "web-2 CRITICAL\n"]
with open(OUTPUT / "status.txt", "w", encoding="utf-8") as f:
    f.writelines(lines)

# "x" = exclusive create: fails if the file already exists (protects important files)
safe_file = OUTPUT / "do_not_overwrite.txt"
if safe_file.exists():
    print(f"{safe_file.name} already exists - not touching it")
else:
    with open(safe_file, "x", encoding="utf-8") as f:
        f.write("created once\n")
    print(f"Created {safe_file.name}")
