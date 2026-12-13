r"""Step 2c: the same interface, implemented with google-cloud-storage (Lesson 19)."""

import base64
import os
from pathlib import Path

from google.api_core import exceptions
from google.cloud import storage

from storage_base import RemoteObject, Storage, StorageError


class GCSStorage(Storage):
    def __init__(self, bucket: str, prefix: str = ""):
        self.prefix = prefix
        project = os.getenv("GOOGLE_CLOUD_PROJECT")          # None = take it from gcloud / ADC
        self.client = storage.Client(project=project)
        self.bucket = self.client.bucket(bucket)

    @property
    def uri(self) -> str:
        return f"gs://{self.bucket.name}/{self.prefix}"

    def list_objects(self) -> dict[str, RemoteObject]:
        found = {}
        try:
            for blob in self.client.list_blobs(self.bucket, prefix=self.prefix):
                key = blob.name[len(self.prefix):]
                # Cloud Storage gives MD5 as base64 - turn it into hex, like S3's ETag
                md5 = base64.b64decode(blob.md5_hash).hex() if blob.md5_hash else None
                found[key] = RemoteObject(key, blob.size, md5)
        except exceptions.GoogleAPICallError as error:
            raise StorageError(f"{self.uri}: {error}") from error
        return found

    def upload(self, local_path: Path, key: str, content_type: str) -> None:
        try:
            self.bucket.blob(self.prefix + key).upload_from_filename(str(local_path), content_type=content_type)
        except exceptions.GoogleAPICallError as error:
            raise StorageError(f"{self.uri}{key}: {error}") from error

    def download(self, key: str, local_path: Path) -> None:
        local_path.parent.mkdir(parents=True, exist_ok=True)
        try:
            self.bucket.blob(self.prefix + key).download_to_filename(str(local_path))
        except exceptions.GoogleAPICallError as error:
            raise StorageError(f"{self.uri}{key}: {error}") from error

    def delete(self, key: str) -> None:
        try:
            self.bucket.blob(self.prefix + key).delete()
        except exceptions.NotFound:
            pass                                             # already gone: that's what we wanted
        except exceptions.GoogleAPICallError as error:
            raise StorageError(f"{self.uri}{key}: {error}") from error
