# Lesson 05 - Part 7: Real-world example (Cloud + GenAI)
# Run: python lesson-05-if-else\07_real_world_example.py

# --- Cloud: server health check ---
server = "web-1"
cpu = 88.5
memory = 91.0
disk = 45.0

if cpu > 90 or memory > 90:
    health = "CRITICAL"
elif cpu > 75 or memory > 75:
    health = "WARNING"
else:
    health = "HEALTHY"
print(f"[{health}] {server}: CPU {cpu}%, Memory {memory}%, Disk {disk}%")

# --- Cloud: settings for each environment ---
VALID_ENVS = ("dev", "staging", "prod")
env = " PROD ".strip().lower()        # settings often arrive messy
if env not in VALID_ENVS:
    print(f"Unknown environment: {env}")
elif env == "prod":
    replicas, log_level = 3, "WARNING"
    print(f"{env}: {replicas} replicas, log level {log_level}")
else:
    replicas, log_level = 1, "DEBUG"
    print(f"{env}: {replicas} replicas, log level {log_level}")

# --- Cloud: budget alert ---
monthly_budget = 500.0
spent = 455.0
used = spent / monthly_budget
if used >= 1:
    print(f"Budget EXCEEDED: {used:.0%} used")
elif used >= 0.8:
    print(f"Budget warning: {used:.0%} used")
else:
    print(f"Budget OK: {used:.0%} used")

# --- GenAI: check the AI answer before showing it to the user ---
ai_answer = "  Restart the service and check the database connection.  ".strip()
MAX_LENGTH = 200
if not ai_answer:
    print("AI returned nothing. Please try again.")
elif "password" in ai_answer.lower() or "secret" in ai_answer.lower():
    print("Answer blocked: it may contain sensitive data.")
elif len(ai_answer) > MAX_LENGTH:
    print("Answer:", ai_answer[:MAX_LENGTH] + "...")
else:
    print("Answer:", ai_answer)

# --- GenAI: pick a model based on the question length ---
question = "Summarize this 40-page architecture document"
model = "large-model" if len(question.split()) > 4 else "small-fast-model"
print(f"Using {model} for: {question}")
