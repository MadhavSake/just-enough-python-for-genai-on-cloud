# Lesson 17 - Exercise 2 solution: Buckets sorted by age
# Run: python lesson-17-aws-boto3-basics\solutions\ex2_bucket_ages.py

from datetime import datetime, timezone

import boto3

buckets = boto3.client("s3").list_buckets()["Buckets"]
now = datetime.now(timezone.utc)                   # CreationDate is in UTC, so compare with UTC

if not buckets:
    print("No buckets yet.")
for bucket in sorted(buckets, key=lambda b: b["CreationDate"]):
    age_days = (now - bucket["CreationDate"]).days
    print(f"{bucket['Name']:<30} {bucket['CreationDate']:%Y-%m-%d}  {age_days:>4} days old")
print(f"Total: {len(buckets)}")
