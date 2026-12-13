# Lesson 19 - Exercise 5 solution: Multi-cloud backup - copy the GCS lab bucket to the S3 lab bucket
# Run: python lesson-19-google-cloud-python\solutions\ex5_backup_to_s3.py
# Needs BOTH lab buckets: run Lesson 18's 01_buckets.py and this lesson's 02_buckets.py first
# (real clouds, or practice mode with moto_server + the Cloud Storage emulator).

import json
import sys
from pathlib import Path

HERE = Path(__file__).parent.parent
sys.path.insert(0, str(HERE))

import boto3
from botocore.exceptions import ClientError
from google.cloud import storage

import gcp

aws_state = HERE.parent / "lesson-18-boto3-s3-ec2" / "output" / "state.json"
if not aws_state.exists():
    raise SystemExit("No S3 lab bucket. Run lesson-18-boto3-s3-ec2\\01_buckets.py first.")
s3_bucket = json.loads(aws_state.read_text(encoding="utf-8"))["bucket"]
s3 = boto3.client("s3")
gcs = storage.Client(project=gcp.project_id())


def s3_size(key: str) -> int | None:
    try:
        return s3.head_object(Bucket=s3_bucket, Key=key)["ContentLength"]
    except ClientError as error:
        if error.response["Error"]["Code"] in ("404", "NoSuchKey"):
            return None
        raise


def backup(prefix_in_s3: str = "gcs-backup/") -> dict:
    copied = skipped = 0
    total = 0
    for blob in gcs.list_blobs(gcp.bucket_name()):
        key = prefix_in_s3 + blob.name
        if s3_size(key) == blob.size:
            skipped += 1
            continue
        s3.put_object(Bucket=s3_bucket, Key=key, Body=blob.download_as_bytes(),
                      ContentType=blob.content_type or "application/octet-stream")
        copied += 1
        total += blob.size
    return {"copied": copied, "skipped": skipped, "bytes": total}


print(f"gs://{gcp.bucket_name()}  ->  s3://{s3_bucket}/gcs-backup/")
for run in (1, 2):
    result = backup()
    print(f"Run {run}: copied {result['copied']} ({gcp.human_size(result['bytes'])}), skipped {result['skipped']}")
keys = [o["Key"] for o in s3.list_objects_v2(Bucket=s3_bucket, Prefix="gcs-backup/").get("Contents", [])]
print(f"In S3 now: {len(keys)} object(s), e.g. {keys[:2]}")
