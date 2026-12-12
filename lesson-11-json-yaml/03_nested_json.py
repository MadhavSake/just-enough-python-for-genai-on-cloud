# Lesson 11 - Part 3: Reading nested JSON (the shape of real API responses)
# Run: python lesson-11-json-yaml\03_nested_json.py

import json
from pathlib import Path

DATA = Path(__file__).parent / "sample_data"

# --- An AI response (a simplified Amazon Bedrock "Converse" response) ---
with open(DATA / "bedrock_response.json", encoding="utf-8") as f:
    response = json.load(f)

# Read it step by step, left to right: dict -> dict -> dict -> list -> dict
answer = response["output"]["message"]["content"][0]["text"]
print("AI answer:", answer)
print("Tokens:", response["usage"]["totalTokens"], "| Time:", response["metrics"]["latencyMs"], "ms")

# Safe reading with get(): no crash if a key is missing
cache = response.get("usage", {}).get("cacheReadTokens", 0)
print("Cached tokens:", cache)

# --- A cloud response (the shape boto3 returns for EC2 describe_instances) ---
with open(DATA / "ec2_instances.json", encoding="utf-8") as f:
    ec2 = json.load(f)

# Instances are inside Reservations -> loop twice
for reservation in ec2["Reservations"]:
    for inst in reservation["Instances"]:
        print(inst["InstanceId"], inst["InstanceType"], inst["State"]["Name"])

# Tags come as a LIST of {"Key": ..., "Value": ...}. Turn them into a normal dict:
first = ec2["Reservations"][0]["Instances"][0]
tags = {t["Key"]: t["Value"] for t in first["Tags"]}
print("Tags as dict:", tags, "-> Name:", tags.get("Name", "<no name>"))
