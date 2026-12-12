# Lesson 07 - Part 7: Real-world example (Cloud + GenAI)
# Run: python lesson-07-dicts-sets\07_real_world_example.py

# --- Cloud: server inventory as a list of dicts ---
servers = [
    {"name": "web-1", "region": "ap-south-1", "cpu": 45.0, "cost": 62.5},
    {"name": "web-2", "region": "us-east-1", "cpu": 93.5, "cost": 62.5},
    {"name": "db-1", "region": "ap-south-1", "cpu": 78.0, "cost": 140.0},
]
cost_by_region = {}
for s in servers:
    cost_by_region[s["region"]] = cost_by_region.get(s["region"], 0) + s["cost"]
print("Cost by region:", cost_by_region)
print("Busy servers:", [s["name"] for s in servers if s["cpu"] > 90])
print()

# --- Cloud: check that every resource has the required tags ---
REQUIRED_TAGS = {"owner", "env", "cost-center"}
resource_tags = {"owner": "platform-team", "env": "prod"}
missing = REQUIRED_TAGS - set(resource_tags)
if missing:
    print("Missing tags:", sorted(missing))
else:
    print("All required tags present")
print()

# --- Cloud: default settings + environment overrides ---
DEFAULTS = {"replicas": 1, "log_level": "DEBUG", "region": "ap-south-1"}
PROD_OVERRIDES = {"replicas": 3, "log_level": "WARNING"}
config = DEFAULTS | PROD_OVERRIDES
for key, value in config.items():
    print(f"  {key} = {value}")
print()

# --- GenAI: a chat conversation in the format AI APIs expect ---
messages = [{"role": "system", "content": "You are a concise cloud expert."}]
messages.append({"role": "user", "content": "My pod keeps restarting. Why?"})
messages.append({"role": "assistant", "content": "It may be running out of memory."})
messages.append({"role": "user", "content": "How do I check that?"})

role_counts = {}
for m in messages:
    role_counts[m["role"]] = role_counts.get(m["role"], 0) + 1
print("Messages per role:", role_counts)

# Keep the system message + only the last 2 messages to save tokens
trimmed = [messages[0]] + messages[-2:]
print("Sent to AI:")
for m in trimmed:
    print(f"  {m['role']}: {m['content']}")

# --- GenAI: an AI answer often comes back as a dict ---
response = {"answer": "Run kubectl describe pod.", "usage": {"input_tokens": 52, "output_tokens": 9}}
total_tokens = response["usage"]["input_tokens"] + response["usage"]["output_tokens"]
print(f"Answer: {response['answer']} (tokens used: {total_tokens})")
