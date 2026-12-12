# Lesson 07 - Exercise 5 solution: AI chat message manager
# Run: python lesson-07-dicts-sets\solutions\ex5_chat_messages.py

MAX_RECENT = 2

messages = [{"role": "system", "content": "You are a helpful DevOps assistant."}]
conversation = [
    ("user", "How do I scale my app?"),
    ("assistant", "Increase the number of replicas."),
    ("user", "Can it scale automatically?"),
    ("assistant", "Yes, use a horizontal autoscaler."),
]
for role, content in conversation:
    messages.append({"role": role, "content": content})

# Words per role
words = {}
for m in messages:
    words[m["role"]] = words.get(m["role"], 0) + len(m["content"].split())

# Keep the system message + the last MAX_RECENT messages
trimmed = [messages[0]] + messages[-MAX_RECENT:]
roles_used = {m["role"] for m in trimmed}

print(f"Total messages : {len(messages)}")
print(f"Words per role : {words}")
print(f"Trimmed to     : {len(trimmed)} messages")
print(f"Roles in trim  : {sorted(roles_used)}")
print("Prompt:")
for m in trimmed:
    print(f"[{m['role']}] {m['content']}")
