# Lesson 18 - Part 3: Listing objects - keys, prefixes and "folders"
# Run: python lesson-18-boto3-s3-ec2\03_list_and_prefixes.py

import boto3

import lab

s3 = boto3.client("s3", region_name=lab.region())
bucket = lab.bucket_name()

# Upload the sample files, keeping their folder structure in the key
samples = lab.HERE / "sample_files"
for path in sorted(samples.rglob("*")):
    if path.is_file():
        key = path.relative_to(samples).as_posix()          # "reports/2026-12-01-costs.json" - always "/"
        s3.upload_file(str(path), bucket, key)
print("Uploaded sample_files/")

paginator = s3.get_paginator("list_objects_v2")             # max 1,000 keys per page

# Everything in the bucket
total_size = 0
for page in paginator.paginate(Bucket=bucket):
    for obj in page.get("Contents", []):                    # no "Contents" key when the bucket is empty!
        total_size += obj["Size"]
        print(f"  {obj['Key']:<40} {lab.human_size(obj['Size']):>8}  {obj['LastModified']:%Y-%m-%d %H:%M}")
print(f"Total: {lab.human_size(total_size)}")

# Only one "folder": S3 has no real folders - just keys that start with the same prefix
reports = [obj["Key"] for page in paginator.paginate(Bucket=bucket, Prefix="reports/")
           for obj in page.get("Contents", [])]
print(f"Prefix 'reports/': {reports}")

# Top-level "folders": Delimiter="/" groups keys by the part before the first "/"
response = s3.list_objects_v2(Bucket=bucket, Delimiter="/")
folders = [p["Prefix"] for p in response.get("CommonPrefixes", [])]
files = [obj["Key"] for obj in response.get("Contents", [])]
print(f"Top level: folders {folders}, files {files}")
