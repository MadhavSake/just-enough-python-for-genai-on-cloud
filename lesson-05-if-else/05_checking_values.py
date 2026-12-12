# Lesson 05 - Part 5: Checking values safely
# Run: python lesson-05-if-else\05_checking_values.py

# --- in: is the value inside a list, tuple or string? ---
VALID_ENVS = ("dev", "staging", "prod")
env = "qa"
if env in VALID_ENVS:
    print(f"{env} is valid")
else:
    print(f"{env} is NOT valid. Use one of: {', '.join(VALID_ENVS)}")

# --- Check before removing (fixes a mistake from Lesson 04) ---
servers = ["web-1", "db-1"]
if "web-9" in servers:
    servers.remove("web-9")
else:
    print("web-9 is not in the list, nothing to remove")

# --- Check before converting text to a number (fixes a mistake from Lesson 02) ---
replicas_text = "3"
if replicas_text.isdigit():
    replicas = int(replicas_text)
    print(f"Replicas: {replicas}")
else:
    print("Replicas must be a whole number")

# --- Truthy and falsy: empty things count as False ---
ai_answer = ""
if ai_answer:
    print("Got an answer")
else:
    print("The AI answer is empty!")

queue = []
if not queue:
    print("No jobs waiting")

# --- None means "no value yet". Check it with: is None ---
api_key = None
if api_key is None:
    print("API key is missing")
