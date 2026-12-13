# Lesson 18 - Exercise 1 solution: Upload a whole folder, with the right content types
# Run: python lesson-18-boto3-s3-ec2\solutions\ex1_upload_folder.py

import mimetypes
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

import boto3

import lab


def upload_folder(s3, folder: Path, bucket: str, prefix: str) -> int:
    count = 0
    for path in sorted(folder.rglob("*")):
        if not path.is_file():
            continue
        key = f"{prefix.rstrip('/')}/{path.relative_to(folder).as_posix()}"
        content_type = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
        s3.upload_file(str(path), bucket, key, ExtraArgs={"ContentType": content_type})
        print(f"  {key:<52} {content_type}")
        count += 1
    return count


s3 = boto3.client("s3", region_name=lab.region())
n = upload_folder(s3, lab.HERE / "sample_files", lab.bucket_name(), "backup/sample_files")
print(f"Uploaded {n} files")
