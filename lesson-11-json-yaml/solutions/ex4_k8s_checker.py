# Lesson 11 - Exercise 4 solution: Kubernetes manifest checker
# Run: python lesson-11-json-yaml\solutions\ex4_k8s_checker.py
# Needs PyYAML: pip install pyyaml

import yaml
from pathlib import Path

path = Path(__file__).parent.parent / "sample_data" / "deployment.yaml"

def check_container(c: dict) -> list[str]:
    problems = []
    image = c["image"]
    if ":" not in image or image.endswith(":latest"):
        problems.append("image tag is 'latest' (not pinned)")
    limits = c.get("resources", {}).get("limits", {})
    if "memory" not in limits:
        problems.append("no memory limit")
    if "cpu" not in limits:
        problems.append("no CPU limit")
    return problems

with open(path, encoding="utf-8") as f:
    docs = list(yaml.safe_load_all(f))

total_problems = 0
for doc in docs:
    if doc["kind"] != "Deployment":
        continue
    print(f"Deployment {doc['metadata']['name']} ({doc['spec']['replicas']} replicas)")
    for c in doc["spec"]["template"]["spec"]["containers"]:
        problems = check_container(c)
        total_problems += len(problems)
        status = "OK" if not problems else "; ".join(problems)
        print(f"  {c['name']:<12} {status}")
print(f"Problems found: {total_problems}")
