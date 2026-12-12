# Lesson 11 - Part 6: Reading a Kubernetes manifest
# Run: python lesson-11-json-yaml\06_k8s_manifest.py
# Needs PyYAML (once): pip install pyyaml

import yaml
from pathlib import Path

MANIFEST = Path(__file__).parent / "sample_data" / "deployment.yaml"

# One file can hold several YAML documents separated by "---".
# safe_load_all gives you each document, one by one.
with open(MANIFEST, encoding="utf-8") as f:
    docs = list(yaml.safe_load_all(f))

print(f"{len(docs)} documents found")
for doc in docs:
    print(f"- {doc['kind']}: {doc['metadata']['name']}")

deployment = next(d for d in docs if d["kind"] == "Deployment")    # the first Deployment
print("Replicas:", deployment["spec"]["replicas"])

containers = deployment["spec"]["template"]["spec"]["containers"]
for c in containers:
    image = c["image"]
    tag = image.split(":")[-1] if ":" in image else "latest"
    limits = c.get("resources", {}).get("limits")
    print(f"  container {c['name']:<12} image tag: {tag:<7} limits: {limits}")
