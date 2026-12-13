r"""Step 2b: the Storage interface, implemented with boto3 (Lessons 17-18)."""

from pathlib import Path

import boto3
from botocore.config import Config
from botocore.exceptions import BotoCoreError, ClientError

from storage_base import RemoteObject, Storage, StorageError


class S3Storage(Storage):
    def __init__(self, bucket: str, prefix: str = ""):
        self.bucket, self.prefix = bucket, prefix
        self.s3 = boto3.client("s3", config=Config(retries={"mode": "standard", "max_attempts": 5},
                                                   connect_timeout=5, read_timeout=30))

    @property
    def uri(self) -> str:
        return f"s3://{self.bucket}/{self.prefix}"

    def list_objects(self) -> dict[str, RemoteObject]:
        found = {}
        try:
            for page in self.s3.get_paginator("list_objects_v2").paginate(Bucket=self.bucket, Prefix=self.prefix):
                for obj in page.get("Contents", []):
                    key = obj["Key"][len(self.prefix):]
                    etag = obj["ETag"].strip('"')
                    # For single-part uploads the ETag IS the MD5. Multipart ETags look like "abc...-3".
                    found[key] = RemoteObject(key, obj["Size"], None if "-" in etag else etag)
        except (ClientError, BotoCoreError) as error:
            raise StorageError(f"{self.uri}: {error}") from error
        return found

    def upload(self, local_path: Path, key: str, content_type: str) -> None:
        try:
            # put_object = always ONE part, so the ETag stays a plain MD5 (fine for files up to 5 GB)
            with open(local_path, "rb") as f:
                self.s3.put_object(Bucket=self.bucket, Key=self.prefix + key, Body=f, ContentType=content_type)
        except (ClientError, BotoCoreError) as error:
            raise StorageError(f"{self.uri}{key}: {error}") from error

    def download(self, key: str, local_path: Path) -> None:
        local_path.parent.mkdir(parents=True, exist_ok=True)
        try:
            self.s3.download_file(self.bucket, self.prefix + key, str(local_path))
        except (ClientError, BotoCoreError) as error:
            raise StorageError(f"{self.uri}{key}: {error}") from error

    def delete(self, key: str) -> None:
        try:
            self.s3.delete_object(Bucket=self.bucket, Key=self.prefix + key)
        except (ClientError, BotoCoreError) as error:
            raise StorageError(f"{self.uri}{key}: {error}") from error
