# Lesson 18 - Exercise 2 solution: Size of each top-level "folder" in the bucket
# Run: python lesson-18-boto3-s3-ec2\solutions\ex2_folder_sizes.py

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

import boto3

import lab

s3 = boto3.client("s3", region_name=lab.region())
totals: dict[str, list[int]] = {}                 # folder -> [object count, bytes]
for page in s3.get_paginator("list_objects_v2").paginate(Bucket=lab.bucket_name()):
    for obj in page.get("Contents", []):
        folder = obj["Key"].split("/")[0] + "/" if "/" in obj["Key"] else "(top level)"
        entry = totals.setdefault(folder, [0, 0])
        entry[0] += 1
        entry[1] += obj["Size"]

for folder, (count, size) in sorted(totals.items(), key=lambda item: -item[1][1]):
    print(f"{folder:<14} {count:>3} objects  {lab.human_size(size):>8}")
print(f"{'TOTAL':<14} {sum(c for c, _ in totals.values()):>3} objects  "
      f"{lab.human_size(sum(s for _, s in totals.values())):>8}")
