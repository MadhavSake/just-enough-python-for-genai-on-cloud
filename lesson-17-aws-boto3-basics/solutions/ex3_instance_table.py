# Lesson 17 - Exercise 3 solution: An EC2 instance table for one region
# Run: python lesson-17-aws-boto3-basics\solutions\ex3_instance_table.py [region]

import sys

import boto3


def tags_to_dict(tags):
    return {tag["Key"]: tag["Value"] for tag in tags or []}


region = sys.argv[1] if len(sys.argv) > 1 else None          # None = your default region
ec2 = boto3.client("ec2", region_name=region)

rows = []
for page in ec2.get_paginator("describe_instances").paginate():
    for reservation in page["Reservations"]:
        for inst in reservation["Instances"]:
            rows.append((tags_to_dict(inst.get("Tags")).get("Name", "-"), inst["InstanceId"],
                         inst["InstanceType"], inst["State"]["Name"], f"{inst['LaunchTime']:%Y-%m-%d}"))

print(f"Region: {ec2.meta.region_name}")
print(f"{'NAME':<16}{'ID':<22}{'TYPE':<11}{'STATE':<10}LAUNCHED")
for row in sorted(rows):
    print(f"{row[0]:<16}{row[1]:<22}{row[2]:<11}{row[3]:<10}{row[4]}")

counts: dict[str, int] = {}
for row in rows:
    counts[row[3]] = counts.get(row[3], 0) + 1
print(f"{len(rows)} instance(s): " + (", ".join(f"{n} {state}" for state, n in sorted(counts.items())) or "none"))
