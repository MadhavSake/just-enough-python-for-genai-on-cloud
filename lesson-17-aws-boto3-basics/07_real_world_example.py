# Lesson 17 - Part 7: Real-world example - a read-only AWS account inventory
# Run: python lesson-17-aws-boto3-basics\07_real_world_example.py
# Looks at EVERY enabled region, so you find forgotten servers that cost money.
# Only read-only "describe/list" calls: safe and free.

import json
from datetime import datetime, timezone
from pathlib import Path

import boto3
from botocore.config import Config
from botocore.exceptions import ClientError

# Timeouts + automatic retries for throttling (429-style "slow down" errors)
AWS_CONFIG = Config(connect_timeout=5, read_timeout=15, retries={"mode": "standard", "max_attempts": 5})


def tags_to_dict(tags):
    return {tag["Key"]: tag["Value"] for tag in tags or []}


def instances_in(region: str) -> list[dict]:
    ec2 = boto3.client("ec2", region_name=region, config=AWS_CONFIG)
    found = []
    for page in ec2.get_paginator("describe_instances").paginate():
        for reservation in page["Reservations"]:
            for inst in reservation["Instances"]:
                found.append({
                    "region": region,
                    "id": inst["InstanceId"],
                    "type": inst["InstanceType"],
                    "state": inst["State"]["Name"],
                    "name": tags_to_dict(inst.get("Tags")).get("Name", ""),
                    "launched": inst["LaunchTime"].isoformat(),
                })
    return found


def main() -> None:
    account = boto3.client("sts", config=AWS_CONFIG).get_caller_identity()["Account"]
    ec2 = boto3.client("ec2", config=AWS_CONFIG)
    regions = sorted(r["RegionName"] for r in ec2.describe_regions()["Regions"])
    print(f"Account ...{account[-4:]}: scanning {len(regions)} regions")

    instances, skipped = [], []
    for region in regions:
        try:
            instances += instances_in(region)
        except ClientError as error:              # e.g. a region your user may not use
            skipped.append(f"{region} ({error.response['Error']['Code']})")

    s3 = boto3.client("s3", config=AWS_CONFIG)
    buckets = [{"name": b["Name"], "created": b["CreationDate"].isoformat()}
               for b in s3.list_buckets()["Buckets"]]

    by_state: dict[str, int] = {}
    for inst in instances:
        by_state[inst["state"]] = by_state.get(inst["state"], 0) + 1

    print(f"EC2 instances: {len(instances)} {by_state}")
    for inst in instances:
        if inst["state"] == "running":
            print(f"  RUNNING (costs money): {inst['region']} {inst['id']} {inst['type']} {inst['name']}")
    print(f"S3 buckets   : {len(buckets)}")
    if skipped:
        print(f"Skipped      : {', '.join(skipped)}")

    report = {
        "account_last4": account[-4:],                 # don't spread full account ids around
        "generated_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "regions_scanned": len(regions),
        "instances": instances,
        "instances_by_state": by_state,
        "buckets": buckets,
        "skipped_regions": skipped,
    }
    out = Path(__file__).parent / "output" / "inventory.json"
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(f"Saved        : {out.parent.name}/{out.name}")


if __name__ == "__main__":
    main()
