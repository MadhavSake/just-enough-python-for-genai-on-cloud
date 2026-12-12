# Lesson 06 - Part 7: Real-world example (Cloud + GenAI)
# Run: python lesson-06-loops\07_real_world_example.py

# --- Cloud: health check for every server ---
servers = ["web-1", "web-2", "db-1", "cache-1"]
cpu_values = [45.0, 93.5, 78.0, 97.2]
critical = []
for server, cpu in zip(servers, cpu_values):
    status = "CRITICAL" if cpu > 90 else "OK"
    print(f"{server:<8} {cpu:>5}%  {status}")
    if status == "CRITICAL":
        critical.append(server)
print(f"Critical servers ({len(critical)}): {', '.join(critical)}")
print()

# --- Cloud: read many log lines and count each level ---
logs = [
    "2026-12-12 10:00:01 INFO app started",
    "2026-12-12 10:00:05 ERROR database timeout",
    "2026-12-12 10:00:09 WARNING slow response",
    "2026-12-12 10:00:12 ERROR disk full",
    "2026-12-12 10:00:15 INFO request done",
]
errors, warnings = 0, 0
for line in logs:
    level = line.split(" ")[2]
    if level == "ERROR":
        errors += 1
        print("  ->", line)
    elif level == "WARNING":
        warnings += 1
print(f"Errors: {errors} | Warnings: {warnings} | Total lines: {len(logs)}")
print()

# --- GenAI: split a long document into chunks (used in RAG) ---
document = "Python is simple. Cloud platforms run apps. AI models answer questions using your own documents."
CHUNK_SIZE = 40
chunks = []
for start in range(0, len(document), CHUNK_SIZE):
    chunks.append(document[start:start + CHUNK_SIZE])
for i, chunk in enumerate(chunks, start=1):
    print(f"Chunk {i}: '{chunk}'")
print()

# --- GenAI: find which chunks mention a word in the user's question ---
keyword = "ai"
matches = [i for i, chunk in enumerate(chunks, start=1) if keyword in chunk.lower()]
print(f"Chunks that mention '{keyword}': {matches}")

# --- GenAI: process requests in small batches (APIs limit how many at once) ---
questions = ["Q1", "Q2", "Q3", "Q4", "Q5"]
BATCH_SIZE = 2
for start in range(0, len(questions), BATCH_SIZE):
    batch = questions[start:start + BATCH_SIZE]
    print("Sending batch:", batch)
