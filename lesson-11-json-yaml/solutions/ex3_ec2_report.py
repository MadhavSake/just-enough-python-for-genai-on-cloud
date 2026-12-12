# Lesson 11 - Exercise 3 solution: EC2 inventory report
# Run: python lesson-11-json-yaml\solutions\ex3_ec2_report.py

import json
from pathlib import Path

path = Path(__file__).parent.parent / "sample_data" / "ec2_instances.json"
ec2 = json.loads(path.read_text(encoding="utf-8"))

print(f"{'Instance ID':<21}{'Name':<12}{'Type':<11}{'State':<9}AZ")
counts = {}
for reservation in ec2["Reservations"]:
    for inst in reservation["Instances"]:
        tags = {t["Key"]: t["Value"] for t in inst.get("Tags", [])}
        state = inst["State"]["Name"]
        counts[state] = counts.get(state, 0) + 1
        print(f"{inst['InstanceId']:<21}{tags.get('Name', '<no name>'):<12}"
              f"{inst['InstanceType']:<11}{state:<9}{inst['Placement']['AvailabilityZone']}")
print("By state:", counts)
