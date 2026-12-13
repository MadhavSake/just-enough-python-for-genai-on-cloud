# Lesson 17 - Part 4: Reading responses - nested dicts and lists
# Run: python lesson-17-aws-boto3-basics\04_reading_responses.py

import boto3

s3 = boto3.client("s3")
ec2 = boto3.client("ec2")

# ---- S3: a list of dicts under one key ----
buckets = s3.list_buckets()["Buckets"]
print(f"{len(buckets)} bucket(s)")
for bucket in buckets:
    created = bucket["CreationDate"]          # boto3 gives you a real datetime, not text
    print(f"  {bucket['Name']:<30} created {created:%Y-%m-%d}")


# ---- EC2: deeper nesting - Reservations -> Instances -> Tags ----
def tags_to_dict(tags: list[dict] | None) -> dict:
    """AWS tags come as [{"Key": "Name", "Value": "web-1"}] -> {"Name": "web-1"}"""
    return {tag["Key"]: tag["Value"] for tag in tags or []}


response = ec2.describe_instances()
instances = [inst for res in response["Reservations"] for inst in res["Instances"]]
print(f"{len(instances)} instance(s) in {ec2.meta.region_name}")
for inst in instances:
    name = tags_to_dict(inst.get("Tags")).get("Name", "(no name)")   # .get: Tags may be missing
    print(f"  {inst['InstanceId']}  {inst['InstanceType']:<10} {inst['State']['Name']:<8} {name}")

# Tip: to see the full shape of a response, print it nicely once:
#   import json; print(json.dumps(response, indent=2, default=str))
# default=str turns datetimes into text, because JSON has no date type.
