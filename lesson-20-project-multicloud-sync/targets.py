r"""Step 4: turn a Target from the config into the right Storage object (a "factory")."""

from config_loader import Target
from storage_base import Storage


def make_storage(target: Target, base_folder) -> Storage:
    # Imports happen only for the provider you use: no boto3 needed for a GCS-only setup
    if target.provider == "local":
        from local_storage import LocalStorage
        return LocalStorage(base_folder / target.location, target.prefix, display=target.location + "/" + target.prefix)
    if target.provider == "s3":
        from s3_storage import S3Storage
        return S3Storage(target.location, target.prefix)
    if target.provider == "gcs":
        from gcs_storage import GCSStorage
        return GCSStorage(target.location, target.prefix)
    raise ValueError(f"unknown provider {target.provider!r}")
