# Lesson 18 - Exercise 4 solution: A presigned upload link with a size check
# Run: python lesson-18-boto3-s3-ec2\solutions\ex4_presigned_upload.py

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

import boto3
import requests

import lab

MAX_BYTES = 1024


def upload_link(s3, bucket: str, key: str, content_type: str, seconds: int = 600) -> str:
    return s3.generate_presigned_url("put_object", ExpiresIn=seconds,
                                     Params={"Bucket": bucket, "Key": key, "ContentType": content_type})


def check_upload(s3, bucket: str, key: str) -> str:
    size = s3.head_object(Bucket=bucket, Key=key)["ContentLength"]
    if size > MAX_BYTES:
        s3.delete_object(Bucket=bucket, Key=key)               # too big: remove it
        return f"{key}: {size} bytes - too big, deleted"
    return f"{key}: {size} bytes - accepted"


s3 = boto3.client("s3", region_name=lab.region())
bucket = lab.bucket_name()
for name, body in (("small.txt", b"short feedback"), ("big.txt", b"x" * 5000)):
    key = f"uploads/{name}"
    url = upload_link(s3, bucket, key, "text/plain")
    status = requests.put(url, data=body, headers={"Content-Type": "text/plain"}, timeout=10).status_code
    print(f"PUT {name}: HTTP {status} -> {check_upload(s3, bucket, key)}")
