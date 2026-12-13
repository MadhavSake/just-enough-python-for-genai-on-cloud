r"""Step 1: ONE interface for every place we can store files.

The sync logic only talks to this interface. It never imports boto3 or
google-cloud-storage, so adding a new cloud means adding one class - nothing else changes.
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from pathlib import Path


class StorageError(Exception):
    """Any problem talking to a storage target, whatever the cloud."""


@dataclass
class RemoteObject:
    key: str
    size: int
    md5: str | None          # hex MD5 of the content, or None if the target can't tell us


class Storage(ABC):
    """The contract. ABC = Abstract Base Class: you can't create a Storage directly,
    only a subclass that writes EVERY method marked @abstractmethod."""

    @property
    @abstractmethod
    def uri(self) -> str:
        """Where this target is, e.g. s3://bucket/prefix/"""

    @abstractmethod
    def list_objects(self) -> dict[str, RemoteObject]:
        """All objects under the prefix, by key (key = path relative to the prefix)."""

    @abstractmethod
    def upload(self, local_path: Path, key: str, content_type: str) -> None: ...

    @abstractmethod
    def download(self, key: str, local_path: Path) -> None: ...

    @abstractmethod
    def delete(self, key: str) -> None: ...
