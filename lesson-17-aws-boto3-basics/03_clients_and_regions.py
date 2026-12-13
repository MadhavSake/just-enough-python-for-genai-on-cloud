# Lesson 17 - Part 3: Clients, sessions and regions
# Run: python lesson-17-aws-boto3-basics\03_clients_and_regions.py

import boto3

# The default region comes from your AWS config (set by "aws configure" / "aws login")
ec2 = boto3.client("ec2")
print(f"Default region: {ec2.meta.region_name}")

# You can choose the region per client - each region is a separate set of resources
ec2_virginia = boto3.client("ec2", region_name="us-east-1")
print(f"Second client : {ec2_virginia.meta.region_name}")

# Which regions are turned on for my account? (free, read-only)
regions = sorted(r["RegionName"] for r in ec2.describe_regions()["Regions"])
print(f"{len(regions)} regions enabled, e.g. {regions[:4]}")

# A Session groups settings. Useful when one script works with several accounts or profiles:
#   session = boto3.Session(profile_name="work", region_name="eu-west-1")
session = boto3.Session(region_name="ap-south-1")
s3 = session.client("s3")
print(f"Session client: {s3.meta.region_name}")

# Some services are global (one endpoint for all regions): IAM, and S3 bucket names
print(f"Can this client do describe_instances? {hasattr(ec2, 'describe_instances')}")
print(f"How many operations does the EC2 client have? {len(ec2.meta.service_model.operation_names)}")
