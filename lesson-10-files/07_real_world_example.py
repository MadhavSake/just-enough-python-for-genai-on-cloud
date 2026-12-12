# Lesson 10 - Part 7: Real-world example (Cloud + GenAI)
# Run: python lesson-10-files\07_real_world_example.py

import csv
from pathlib import Path

HERE = Path(__file__).parent
DATA = HERE / "sample_data"
OUTPUT = HERE / "output"
OUTPUT.mkdir(exist_ok=True)

# --- Cloud: extract all ERROR lines from a log into their own file ---
with open(DATA / "app.log", encoding="utf-8") as src, \
     open(OUTPUT / "errors_only.log", "w", encoding="utf-8") as dst:
    error_count = 0
    for line in src:
        if " ERROR " in line:
            dst.write(line)
            error_count += 1
print(f"Saved {error_count} error lines to errors_only.log")

# --- Cloud: CSV inventory -> health report CSV ---
with open(DATA / "servers.csv", newline="", encoding="utf-8") as f:
    servers = list(csv.DictReader(f))
with open(OUTPUT / "health_report.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)                    # csv.writer writes lists as rows
    writer.writerow(["name", "cpu_percent", "status"])
    for s in servers:
        cpu = float(s["cpu_percent"])
        status = "CRITICAL" if cpu > 90 else "WARNING" if cpu > 75 else "OK"
        writer.writerow([s["name"], cpu, status])
print("Saved health_report.csv")

# --- GenAI: load every document in a folder (the first step of RAG) ---
documents = {}
for path in sorted((DATA / "docs").glob("*.txt")):
    documents[path.stem] = path.read_text(encoding="utf-8")
for name, text in documents.items():
    print(f"Loaded {name:<11} {len(text.split()):>3} words")

# --- GenAI: find which documents mention a word, and build a prompt from them ---
question = "Why does my pod restart?"
keyword = "pod"
relevant = [text for text in documents.values() if keyword in text.lower()]
prompt = "Answer using this context:\n" + "\n".join(relevant) + f"\nQuestion: {question}"
(OUTPUT / "prompt.txt").write_text(prompt, encoding="utf-8")
print(f"{len(relevant)} relevant document(s); prompt saved to prompt.txt ({len(prompt)} characters)")

# --- GenAI: save a chat transcript so the conversation isn't lost ---
chat = [("user", "Why does my pod restart?"), ("assistant", "It may be running out of memory.")]
with open(OUTPUT / "chat_transcript.txt", "a", encoding="utf-8") as f:
    for role, content in chat:
        f.write(f"[{role}] {content}\n")
print("Chat appended to chat_transcript.txt")
