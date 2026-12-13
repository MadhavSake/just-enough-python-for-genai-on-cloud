# Lesson 19 - Exercise 3 solution: "Move" reports into a dated archive (copy + delete)
# Run: python lesson-19-google-cloud-python\solutions\ex3_archive_reports.py

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from google.cloud import storage

import gcp


def archive(bucket, source_prefix: str, archive_prefix: str) -> list[str]:
    moved = []
    for blob in list(bucket.client.list_blobs(bucket, prefix=source_prefix)):   # list() first: we change the bucket
        new_name = archive_prefix + blob.name[len(source_prefix):]
        bucket.copy_blob(blob, bucket, new_name)     # 1) copy (server-side: no download)
        blob.delete()                                # 2) delete the original = a "move"
        moved.append(new_name)
    return moved


client = storage.Client(project=gcp.project_id())
bucket = client.bucket(gcp.bucket_name())
moved = archive(bucket, "reports/", f"archive/{date.today():%Y-%m-%d}/reports/")
print(f"Moved {len(moved)} object(s):")
for name in moved:
    print(f"  {name}")
print(f"Left under reports/: {[b.name for b in client.list_blobs(bucket, prefix='reports/')]}")
