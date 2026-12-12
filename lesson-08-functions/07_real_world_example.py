# Lesson 08 - Part 7: Real-world example (Cloud + GenAI)
# Run: python lesson-08-functions\07_real_world_example.py

HOURS_PER_MONTH = 730
VALID_ENVS = ("dev", "staging", "prod")

# ---------- Small reusable helpers ----------
def monthly_cost(cost_per_hour: float, count: int = 1) -> float:
    """Monthly cost for `count` servers."""
    return cost_per_hour * count * HOURS_PER_MONTH

def health_status(cpu: float, warn: float = 75, critical: float = 90) -> str:
    """Turn a CPU value into OK / WARNING / CRITICAL."""
    if cpu > critical:
        return "CRITICAL"
    if cpu > warn:
        return "WARNING"
    return "OK"

def resource_name(env: str, app: str, kind: str) -> str:
    """Build a clean, lowercase cloud resource name."""
    env = env.strip().lower()
    if env not in VALID_ENVS:
        raise ValueError(f"Unknown environment: {env}")
    return f"{env}-{app.strip().lower().replace(' ', '-')}-{kind}"

def build_messages(system: str, question: str, history: list | None = None) -> list[dict]:
    """Build the message list an AI chat API expects."""
    messages = [{"role": "system", "content": system}]
    messages += history or []          # history is optional
    messages.append({"role": "user", "content": question})
    return messages

def estimate_tokens(text: str) -> int:
    """Rough estimate: about 4 characters per token for English text."""
    return max(1, len(text) // 4)

# ---------- Using the helpers ----------
servers = [("web-1", 0.05, 45.0), ("web-2", 0.05, 93.5), ("db-1", 0.20, 78.0)]
total = 0
for name, price, cpu in servers:
    cost = monthly_cost(price)
    total += cost
    print(f"{name:<6} ${cost:>7.2f}  {health_status(cpu)}")
print(f"Total monthly cost: ${total:.2f}")
print(f"Same with 3x servers: ${monthly_cost(0.05, count=3):.2f}")
print()

print(resource_name(" PROD ", "Payments API", "bucket"))
print()

messages = build_messages(
    system="You are a concise cloud expert.",
    question="Why is web-2 at 93% CPU?",
)
for m in messages:
    print(f"{m['role']:>6}: {m['content']}")
all_text = " ".join(m["content"] for m in messages)
print(f"Estimated tokens: {estimate_tokens(all_text)}")
