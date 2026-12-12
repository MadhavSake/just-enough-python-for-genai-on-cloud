# Lesson 04 - Exercise 4 solution: AI chat history
# Run: python lesson-04-lists-tuples\solutions\ex4_chat_history.py

chat_history = []

chat_history.append("User: How do I make my app faster?")
chat_history.append("AI: Add caching and check slow database queries.")
chat_history.append("User: Which cache should I use?")
chat_history.append("AI: Redis is a popular choice.")

recent = chat_history[-2:]            # keep only the last 2 messages
prompt = "\n".join(recent)

print(f"Total messages: {len(chat_history)}")
print(f"First message: {chat_history[0]}")
print("Prompt for the AI:")
print(prompt)
