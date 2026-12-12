# Lesson 10 - Exercise 2 solution: Text statistics
# Run: python lesson-10-files\solutions\ex2_text_stats.py

from pathlib import Path

doc = Path(__file__).parent.parent / "sample_data" / "docs" / "rag.txt"
text = doc.read_text(encoding="utf-8")
lines = text.splitlines()
words = text.split()

print(f"File       : {doc.name}")
print(f"Lines      : {len(lines)}")
print(f"Words      : {len(words)}")
print(f"Characters : {len(text)}")
print(f"Longest line: {max(lines, key=len)}")
