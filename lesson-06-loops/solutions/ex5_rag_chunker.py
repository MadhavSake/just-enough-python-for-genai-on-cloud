# Lesson 06 - Exercise 5 solution: Document chunker with overlap (RAG)
# Run: python lesson-06-loops\solutions\ex5_rag_chunker.py

document = ("Kubernetes runs containers. Containers package apps. "
            "Python apps often call AI models. AI models need clean data.")
CHUNK_SIZE = 30
OVERLAP = 10                     # each chunk repeats the last 10 characters of the previous one
STEP = CHUNK_SIZE - OVERLAP      # so the next chunk starts 20 characters later

chunks = []
for start in range(0, len(document), STEP):
    chunk = document[start:start + CHUNK_SIZE]
    chunks.append(chunk)
    if start + CHUNK_SIZE >= len(document):
        break                    # the last chunk already reached the end

print(f"Document length: {len(document)} characters")
print(f"Chunks created : {len(chunks)}")
for i, chunk in enumerate(chunks, start=1):
    print(f"{i}: '{chunk}'")

keyword = "models"
found = [i for i, chunk in enumerate(chunks, start=1) if keyword in chunk.lower()]
print(f"Chunks containing '{keyword}': {found}")
