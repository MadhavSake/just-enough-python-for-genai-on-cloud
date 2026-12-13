# Lesson 18 - Exercise 3 solution: Download everything under a prefix, skipping files you already have
# Run: python lesson-18-boto3-s3-ec2\solutions\ex3_download_prefix.py

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

import boto3

import lab


def download_prefix(s3, bucket: str, prefix: str, target: Path) -> tuple[int, int]:
    downloaded = skipped = 0
    for page in s3.get_paginator("list_objects_v2").paginate(Bucket=bucket, Prefix=prefix):
        for obj in page.get("Contents", []):
            if obj["Key"].endswith("/"):                       # a "folder marker" object, not a file
                continue
            local = target / obj["Key"][len(prefix):].lstrip("/")
            if local.exists() and local.stat().st_size == obj["Size"]:
                skipped += 1
                continue
            local.parent.mkdir(parents=True, exist_ok=True)
            s3.download_file(bucket, obj["Key"], str(local))
            downloaded += 1
    return downloaded, skipped


s3 = boto3.client("s3", region_name=lab.region())
target = lab.HERE / "output" / "synced_reports"
for run in (1, 2):
    done, skipped = download_prefix(s3, lab.bucket_name(), "reports/", target)
    print(f"Run {run}: downloaded {done}, skipped {skipped} (already up to date)")
print(sorted(p.relative_to(target).as_posix() for p in target.rglob("*") if p.is_file()))
