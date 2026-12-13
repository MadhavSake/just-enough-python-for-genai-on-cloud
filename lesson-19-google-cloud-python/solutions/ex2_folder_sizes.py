# Lesson 19 - Exercise 2 solution: Object count and size per top-level "folder"
# Run: python lesson-19-google-cloud-python\solutions\ex2_folder_sizes.py

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from google.cloud import storage

import gcp

client = storage.Client(project=gcp.project_id())
totals: dict[str, list[int]] = {}
for blob in client.list_blobs(gcp.bucket_name()):
    folder = blob.name.split("/")[0] + "/" if "/" in blob.name else "(top level)"
    entry = totals.setdefault(folder, [0, 0])
    entry[0] += 1
    entry[1] += blob.size

for folder, (count, size) in sorted(totals.items(), key=lambda item: -item[1][1]):
    print(f"{folder:<14} {count:>3} objects  {gcp.human_size(size):>8}")
print(f"{'TOTAL':<14} {sum(c for c, _ in totals.values()):>3} objects  "
      f"{gcp.human_size(sum(s for _, s in totals.values())):>8}")
