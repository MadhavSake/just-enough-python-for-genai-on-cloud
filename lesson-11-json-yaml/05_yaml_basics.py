# Lesson 11 - Part 5: YAML basics
# Run: python lesson-11-json-yaml\05_yaml_basics.py
# Needs PyYAML (once): pip install pyyaml

import yaml        # the PyYAML library
from pathlib import Path

HERE = Path(__file__).parent

# --- Read a YAML file: yaml.safe_load gives normal dicts and lists ---
with open(HERE / "sample_data" / "app_config.yaml", encoding="utf-8") as f:
    config = yaml.safe_load(f)

print(config)
print("App:", config["app"]["name"], "on port", config["app"]["port"])
print("Debug:", config["app"]["debug"], type(config["app"]["debug"]))   # a real bool
print("Environments:", config["environments"])                          # a real list
print("AI temperature:", config["ai"]["temperature"])

# --- Write YAML from Python data ---
new_config = {"app": {"name": "search", "replicas": 2}, "regions": ["ap-south-1", "us-east-1"]}
text = yaml.safe_dump(new_config, sort_keys=False)
print(text)

# --- The same data in JSON and YAML ---
#   JSON: {"app": {"name": "search", "replicas": 2}, "regions": ["ap-south-1", "us-east-1"]}
#   YAML: indentation instead of brackets, "- " for list items, no quotes needed, # comments allowed
