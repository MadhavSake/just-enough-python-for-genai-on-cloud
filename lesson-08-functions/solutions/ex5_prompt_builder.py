# Lesson 08 - Exercise 5 solution: AI prompt builder
# Run: python lesson-08-functions\solutions\ex5_prompt_builder.py

def estimate_tokens(text: str) -> int:
    """About 4 characters per token."""
    return max(1, len(text) // 4)

def build_context(chunks: list[str], max_chunks: int = 2) -> str:
    """Join the most relevant chunks (already sorted) into one context block."""
    return "\n".join(f"- {c}" for c in chunks[:max_chunks])

def build_messages(question: str, chunks: list[str], history: list | None = None,
                   max_chunks: int = 2, **settings) -> dict:
    """Build a full AI request: messages + settings."""
    system = "Answer using ONLY the context below.\nContext:\n" + build_context(chunks, max_chunks)
    messages = [{"role": "system", "content": system}]
    messages += history or []
    messages.append({"role": "user", "content": question})
    return {"messages": messages, **settings}

chunks = [
    "Pods restart when they run out of memory.",
    "Use kubectl describe pod to see restart reasons.",
    "Kubernetes was first released in 2014.",
]
request = build_messages(
    "Why does my pod keep restarting?",
    chunks,
    max_chunks=2,
    model="small-model",
    temperature=0.2,
)

for m in request["messages"]:
    print(f"[{m['role']}]\n{m['content']}\n")
settings = {k: v for k, v in request.items() if k != "messages"}
total_text = " ".join(m["content"] for m in request["messages"])
print(f"Settings: {settings}")
print(f"Messages: {len(request['messages'])} | Estimated tokens: {estimate_tokens(total_text)}")
