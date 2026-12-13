# Lesson 18 - Part 7: Real-world example - publish reports to S3 and share them safely
# Run: python lesson-18-boto3-s3-ec2\07_real_world_example.py
# A job (like the Project #2 log analyzer) writes a report; this publishes it:
#   dated key -> upload with the right content type -> auto-delete after 30 days -> short share link

import json
from datetime import datetime, timezone

import boto3
from botocore.config import Config

import lab

s3 = boto3.client("s3", region_name=lab.region(),
                  config=Config(retries={"mode": "standard", "max_attempts": 5}))
bucket = lab.bucket_name()


def publish_report(project: str, report: dict, markdown: str) -> dict:
    now = datetime.now(timezone.utc)
    # Date-based keys keep things organised and make "all reports from December" one prefix
    prefix = f"reports/{project}/{now:%Y/%m/%d}/{now:%H%M%S}"
    s3.put_object(Bucket=bucket, Key=f"{prefix}/summary.json",
                  Body=json.dumps(report, indent=2).encode("utf-8"),
                  ContentType="application/json", Metadata={"project": project})
    s3.put_object(Bucket=bucket, Key=f"{prefix}/report.md",
                  Body=markdown.encode("utf-8"),
                  ContentType="text/markdown; charset=utf-8", Metadata={"project": project})
    link = s3.generate_presigned_url("get_object", Params={"Bucket": bucket, "Key": f"{prefix}/report.md"},
                                     ExpiresIn=3600)
    return {"prefix": prefix, "link": link}


def expire_old_reports(days: int = 30) -> None:
    """A lifecycle rule: S3 itself deletes objects under reports/ after N days. No script, no cost growth."""
    s3.put_bucket_lifecycle_configuration(Bucket=bucket, LifecycleConfiguration={"Rules": [{
        "ID": f"delete-reports-after-{days}-days",
        "Filter": {"Prefix": "reports/"},
        "Status": "Enabled",
        "Expiration": {"Days": days},
    }]})


def latest_reports(project: str, limit: int = 3) -> list[dict]:
    objects = [obj for page in s3.get_paginator("list_objects_v2").paginate(
                   Bucket=bucket, Prefix=f"reports/{project}/")
               for obj in page.get("Contents", []) if obj["Key"].endswith("summary.json")]
    return sorted(objects, key=lambda o: o["Key"], reverse=True)[:limit]


report = {"project": "shop-platform", "problems": 15, "top": "Out of memory: container OOMKilled"}
markdown = "# Log report: shop-platform\n\n- 15 problems\n- Top: OOMKilled in api\n"

published = publish_report("shop-platform", report, markdown)
print(f"Published under {published['prefix']}/")
expire_old_reports(30)
rules = s3.get_bucket_lifecycle_configuration(Bucket=bucket)["Rules"]
print(f"Lifecycle rule: {rules[0]['ID']} ({rules[0]['Status']})")
print(f"Share link (1 hour): {published['link'][:70]}...")
for obj in latest_reports("shop-platform"):
    print(f"  {obj['Key']}  {lab.human_size(obj['Size'])}")
