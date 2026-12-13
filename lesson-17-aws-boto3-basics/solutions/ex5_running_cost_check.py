# Lesson 17 - Exercise 5 solution: Find running instances in ALL regions and estimate their cost
# Run: python lesson-17-aws-boto3-basics\solutions\ex5_running_cost_check.py
# Read-only. Prices are rough us-east-1 on-demand Linux examples - check the AWS pricing page for real numbers.

import json
from pathlib import Path

import boto3
from botocore.config import Config
from botocore.exceptions import ClientError

HOURLY_USD = {"t3.micro": 0.0104, "t3.small": 0.0208, "t3.medium": 0.0416,
              "t3.large": 0.0832, "m5.large": 0.096, "c5.large": 0.085}
HOURS_PER_MONTH = 730
CONFIG = Config(connect_timeout=5, read_timeout=15, retries={"mode": "standard", "max_attempts": 5})


def running_instances(region: str) -> list[dict]:
    ec2 = boto3.client("ec2", region_name=region, config=CONFIG)
    filters = [{"Name": "instance-state-name", "Values": ["running"]}]   # let AWS do the filtering
    found = []
    for page in ec2.get_paginator("describe_instances").paginate(Filters=filters):
        for reservation in page["Reservations"]:
            for inst in reservation["Instances"]:
                tags = {t["Key"]: t["Value"] for t in inst.get("Tags", [])}
                found.append({"region": region, "id": inst["InstanceId"],
                              "type": inst["InstanceType"], "name": tags.get("Name", "-")})
    return found


regions = sorted(r["RegionName"] for r in boto3.client("ec2", config=CONFIG).describe_regions()["Regions"])
running, unknown_types = [], set()
for region in regions:
    try:
        running += running_instances(region)
    except ClientError as error:
        print(f"skip {region}: {error.response['Error']['Code']}")

total = 0.0
for inst in running:
    price = HOURLY_USD.get(inst["type"])
    if price is None:
        unknown_types.add(inst["type"])
        inst["monthly_usd"] = None
        continue
    inst["monthly_usd"] = round(price * HOURS_PER_MONTH, 2)
    total += inst["monthly_usd"]
    print(f"{inst['region']:<12} {inst['id']:<21} {inst['type']:<9} {inst['name']:<15} ~${inst['monthly_usd']:>7.2f}/month")

print(f"{len(running)} running instance(s) in {len(regions)} regions, about ${total:.2f}/month")
if unknown_types:
    print(f"No price in the table for: {', '.join(sorted(unknown_types))}")

out = Path(__file__).parent.parent / "output" / "running_cost.json"
out.parent.mkdir(exist_ok=True)
out.write_text(json.dumps({"total_monthly_usd": round(total, 2), "instances": running}, indent=2), encoding="utf-8")
print(f"Saved: {out.parent.name}/{out.name}")
