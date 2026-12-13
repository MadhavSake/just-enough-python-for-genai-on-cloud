# Lesson 19 - Part 3: Upload, download and list objects ("blobs")
# Run: python lesson-19-google-cloud-python\03_objects.py

import json

from google.cloud import storage

import gcp

client = storage.Client(project=gcp.project_id())
bucket = client.bucket(gcp.bucket_name())
samples = gcp.HERE / "sample_files"

# 1) Upload files from disk, keeping their folder structure in the name
for path in sorted(samples.rglob("*")):
    if path.is_file():
        blob = bucket.blob(path.relative_to(samples).as_posix())   # a blob = one object
        blob.upload_from_filename(str(path))                       # content type guessed from the name
print("Uploaded sample_files/")

# 2) Upload data straight from Python
report = {"service": "payments", "errors": 3, "status": "investigating"}
blob = bucket.blob("reports/latest.json")
blob.metadata = {"created-by": "lesson-19"}
blob.upload_from_string(json.dumps(report), content_type="application/json")

# 3) Read it back
info = bucket.get_blob("reports/latest.json")                      # None if it doesn't exist
print(f"Size {info.size} bytes, type {info.content_type}, metadata {info.metadata}")
print(f"Downloaded into Python: {json.loads(info.download_as_text())}")

target = gcp.HERE / "output" / "downloads" / "runbook.md"
target.parent.mkdir(parents=True, exist_ok=True)
bucket.blob("notes/runbook.md").download_to_filename(str(target))
print(f"Downloaded to {target.relative_to(gcp.HERE)}")

# 4) List: the iterator fetches the next page by itself - no paginator needed
total = 0
for item in client.list_blobs(bucket, prefix="reports/"):
    total += item.size
    print(f"  {item.name:<35} {gcp.human_size(item.size):>7}  {item.content_type}")
print(f"reports/ total: {gcp.human_size(total)}")

# 5) "Folders": with delimiter="/" the iterator ALSO collects .prefixes - but only after you loop
blobs = client.list_blobs(bucket, delimiter="/")
top_level_files = [b.name for b in blobs]
print(f"Top level: folders {sorted(blobs.prefixes)}, files {top_level_files}")
