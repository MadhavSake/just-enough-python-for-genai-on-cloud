# Lesson 19 - Exercise 1 solution: Upload a folder, skipping files that are already there
# Run: python lesson-19-google-cloud-python\solutions\ex1_upload_folder.py

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from google.cloud import storage

import gcp


def upload_folder(bucket, folder: Path, prefix: str) -> tuple[int, int]:
    existing = {b.name: b.size for b in bucket.client.list_blobs(bucket, prefix=prefix)}   # one listing
    uploaded = skipped = 0
    for path in sorted(folder.rglob("*")):
        if not path.is_file():
            continue
        name = f"{prefix}{path.relative_to(folder).as_posix()}"
        if existing.get(name) == path.stat().st_size:
            skipped += 1
            continue
        bucket.blob(name).upload_from_filename(str(path))
        uploaded += 1
    return uploaded, skipped


client = storage.Client(project=gcp.project_id())
bucket = client.bucket(gcp.bucket_name())
for run in (1, 2):
    done, skipped = upload_folder(bucket, gcp.HERE / "sample_files", "backup/")
    print(f"Run {run}: uploaded {done}, skipped {skipped}")
for blob in client.list_blobs(bucket, prefix="backup/"):
    print(f"  {blob.name:<40} {blob.content_type}")
