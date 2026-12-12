# Lesson 10 - Exercise 5 solution: Document chunker that saves to CSV (RAG prep)
# Run: python lesson-10-files\solutions\ex5_doc_chunker.py

import csv
from pathlib import Path

LESSON = Path(__file__).parent.parent
DOCS = LESSON / "sample_data" / "docs"
OUT = LESSON / "output" / "chunks.csv"
WORDS_PER_CHUNK = 20

def chunk_words(text: str, size: int) -> list[str]:
    """Split text into chunks of `size` words (no word is cut in half)."""
    words = text.split()
    return [" ".join(words[i:i + size]) for i in range(0, len(words), size)]

rows = []
for path in sorted(DOCS.glob("*.txt")):
    chunks = chunk_words(path.read_text(encoding="utf-8"), WORDS_PER_CHUNK)
    for i, chunk in enumerate(chunks, start=1):
        rows.append({"doc": path.stem, "chunk_id": f"{path.stem}-{i}",
                     "word_count": len(chunk.split()), "text": chunk})
    print(f"{path.name:<16} -> {len(chunks)} chunks")

OUT.parent.mkdir(exist_ok=True)
with open(OUT, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["doc", "chunk_id", "word_count", "text"])
    writer.writeheader()
    writer.writerows(rows)

print(f"Total chunks: {len(rows)} -> saved to {OUT.name}")
print(f"First chunk : {rows[0]['text'][:60]}...")
