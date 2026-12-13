# Lesson 18 - Part 4: Presigned URLs - share a private file for a short time
# Run: python lesson-18-boto3-s3-ec2\04_presigned_urls.py

import boto3
import requests

import lab

s3 = boto3.client("s3", region_name=lab.region())
bucket = lab.bucket_name()

# The bucket is private: a normal URL to the object is refused
plain_url = f"{s3.meta.endpoint_url}/{bucket}/notes/runbook.md"
print(f"Plain URL     -> HTTP {requests.get(plain_url, timeout=10).status_code}")

# A presigned URL carries a signature made with YOUR credentials, valid for ExpiresIn seconds
url = s3.generate_presigned_url("get_object",
                                Params={"Bucket": bucket, "Key": "notes/runbook.md"},
                                ExpiresIn=300)               # 5 minutes
print(f"Presigned URL -> {url[:70]}...")
response = requests.get(url, timeout=10)                     # no AWS credentials needed by whoever has the URL
print(f"Download with it -> HTTP {response.status_code}: {response.text.splitlines()[0]}")

# Presigned PUT: let someone UPLOAD one file without giving them AWS access
upload_url = s3.generate_presigned_url("put_object",
                                       Params={"Bucket": bucket, "Key": "uploads/feedback.txt",
                                               "ContentType": "text/plain"},
                                       ExpiresIn=300)
put = requests.put(upload_url, data=b"The AI summary was helpful.",
                   headers={"Content-Type": "text/plain"}, timeout=10)   # must match the signed ContentType
print(f"Upload with presigned PUT -> HTTP {put.status_code}")
print(f"Now in bucket: {s3.head_object(Bucket=bucket, Key='uploads/feedback.txt')['ContentLength']} bytes")
