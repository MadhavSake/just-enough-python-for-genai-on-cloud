# Lesson 04 - Part 7: Real-world example (Cloud + GenAI)
# Run: python lesson-04-lists-tuples\07_real_world_example.py

# --- Cloud: manage a list of servers ---
servers = ["web-1", "web-2", "db-1"]
servers.append("cache-1")             # a new server was created
servers.remove("web-2")               # a server was shut down
print(f"Running servers ({len(servers)}): {', '.join(sorted(servers))}")
print("Is db-1 running?", "db-1" in servers)

# --- Cloud: monthly cost report ---
MONTHS = ("Jul", "Aug", "Sep", "Oct", "Nov", "Dec")    # tuple: never changes
costs = [410.0, 395.5, 520.75, 480.0, 610.2, 575.0]
highest = max(costs)
highest_month = MONTHS[costs.index(highest)]
print(f"Total: ${sum(costs):,.2f} | Average: ${sum(costs) / len(costs):,.2f}")
print(f"Most expensive month: {highest_month} (${highest:,.2f})")
print(f"Last 3 months: {costs[-3:]}")

# --- GenAI: chat history is a list that grows with every message ---
chat_history = []
chat_history.append("User: My server is slow. Why?")
chat_history.append("AI: Check CPU usage and disk space first.")
chat_history.append("User: CPU is at 95%.")
print(f"Messages so far: {len(chat_history)}")
print("Last message:", chat_history[-1])

# Send only the most recent 2 messages to keep the prompt short
prompt = "\n".join(chat_history[-2:])
print("Prompt sent to AI:")
print(prompt)

# --- GenAI: pick the best search results (RAG) ---
# Scores from a search: higher = more relevant to the question
scores = [0.42, 0.91, 0.67, 0.88, 0.15]
top_3 = sorted(scores, reverse=True)[:3]
print("Top 3 scores:", top_3)

# --- GenAI: an "embedding" is just a list of numbers ---
embedding = [0.12, -0.45, 0.88, 0.03]    # real ones have hundreds or thousands of numbers
print(f"Embedding has {len(embedding)} numbers")
