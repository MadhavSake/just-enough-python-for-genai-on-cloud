# Lesson 11 - Part 7: Real-world example (Cloud + GenAI)
# Run: python lesson-11-json-yaml\07_real_world_example.py
# Needs PyYAML (once): pip install pyyaml

import json
import yaml
from pathlib import Path

HERE = Path(__file__).parent
DATA = HERE / "sample_data"
OUTPUT = HERE / "output"
OUTPUT.mkdir(exist_ok=True)

# --- GenAI: read the AI answer, tokens and cost from an API response ---
PRICE_IN, PRICE_OUT = 0.003, 0.015            # example $ per 1000 tokens
response = json.loads((DATA / "bedrock_response.json").read_text(encoding="utf-8"))
answer = response["output"]["message"]["content"][0]["text"]
usage = response["usage"]
cost = usage["inputTokens"] / 1000 * PRICE_IN + usage["outputTokens"] / 1000 * PRICE_OUT
print(f"Answer: {answer}")
print(f"Tokens in/out: {usage['inputTokens']}/{usage['outputTokens']} | cost: ${cost:.5f}")

# --- GenAI: ask the AI for JSON, then turn its text into data ("structured output") ---
ai_text = '{"severity": "high", "service": "payments-api", "action": "increase memory limit"}'
incident = json.loads(ai_text)
print(f"Severity: {incident['severity'].upper()} -> {incident['action']}")

# --- GenAI: save chat history as JSON Lines (one JSON object per line) ---
history_file = OUTPUT / "chat_history.jsonl"
messages = [{"role": "user", "content": "Why is my pod restarting?"},
            {"role": "assistant", "content": answer}]
with open(history_file, "a", encoding="utf-8") as f:
    for m in messages:
        f.write(json.dumps(m, ensure_ascii=False) + "\n")
with open(history_file, encoding="utf-8") as f:
    loaded = [json.loads(line) for line in f if line.strip()]
print(f"History file has {len(loaded)} messages")

# --- Cloud: EC2 inventory from JSON -> running servers with their Name tag ---
ec2 = json.loads((DATA / "ec2_instances.json").read_text(encoding="utf-8"))
running = []
for reservation in ec2["Reservations"]:
    for inst in reservation["Instances"]:
        if inst["State"]["Name"] == "running":
            tags = {t["Key"]: t["Value"] for t in inst.get("Tags", [])}
            running.append(f"{tags.get('Name', inst['InstanceId'])} ({inst['InstanceType']})")
print("Running:", ", ".join(running))

# --- Cloud: check a Kubernetes manifest for risky settings ---
with open(DATA / "deployment.yaml", encoding="utf-8") as f:
    deployment = next(d for d in yaml.safe_load_all(f) if d["kind"] == "Deployment")
for c in deployment["spec"]["template"]["spec"]["containers"]:
    problems = []
    if c["image"].endswith(":latest") or ":" not in c["image"]:
        problems.append("uses 'latest' image tag")
    if "limits" not in c.get("resources", {}):
        problems.append("no resource limits")
    print(f"Container {c['name']}: {'; '.join(problems) if problems else 'OK'}")
