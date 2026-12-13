# Lesson 18 - Part 2: Upload and download files (objects)
# Run: python lesson-18-boto3-s3-ec2\02_upload_download.py

import json

import boto3

import lab

s3 = boto3.client("s3", region_name=lab.region())
bucket = lab.bucket_name()
samples = lab.HERE / "sample_files"

# 1) Upload a file from disk: upload_file(local path, bucket, key)
s3.upload_file(str(samples / "notes" / "runbook.md"), bucket, "notes/runbook.md",
               ExtraArgs={"ContentType": "text/markdown"})
print("Uploaded notes/runbook.md")

# 2) Upload data straight from Python - no file needed
report = {"service": "payments", "errors": 3, "status": "investigating"}
s3.put_object(Bucket=bucket, Key="reports/latest.json",
              Body=json.dumps(report).encode("utf-8"),
              ContentType="application/json",
              Metadata={"created-by": "lesson-18"})        # your own key/value labels
print("Put reports/latest.json")

# 3) Information about an object, without downloading it
head = s3.head_object(Bucket=bucket, Key="reports/latest.json")
print(f"Size {head['ContentLength']} bytes, type {head['ContentType']}, metadata {head['Metadata']}")

# 4) Read an object into Python
obj = s3.get_object(Bucket=bucket, Key="reports/latest.json")
data = json.loads(obj["Body"].read())                    # Body is a stream: read() gives bytes
print(f"Downloaded into Python: {data}")

# 5) Download to a file on disk
target = lab.HERE / "output" / "downloads" / "runbook.md"
target.parent.mkdir(parents=True, exist_ok=True)         # download_file does NOT create folders
s3.download_file(bucket, "notes/runbook.md", str(target))
print(f"Downloaded to {target.relative_to(lab.HERE)}: {target.read_text(encoding='utf-8').splitlines()[0]}")
