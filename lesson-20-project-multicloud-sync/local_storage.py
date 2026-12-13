r"""Step 2a: a Storage that is just a folder on your computer.

Useful for testing the whole tool without any cloud, and as a simple local backup.
"""

import hashlib
import shutil
from pathlib import Path

from storage_base import RemoteObject, Storage, StorageError


def md5_of(path: Path) -> str:
    """MD5 of a file, read in 1 MB pieces so big files don't fill the memory."""
    digest = hashlib.md5()
    with open(path, "rb") as f:
        while chunk := f.read(1024 * 1024):          # := assigns AND tests in one step
            digest.update(chunk)
    return digest.hexdigest()


class LocalStorage(Storage):
    def __init__(self, folder: Path, prefix: str = "", display: str | None = None):
        self.root = Path(folder) / prefix
        self.display = display or self.root.as_posix()

    @property
    def uri(self) -> str:
        return f"local:{self.display.rstrip('/')}/"

    def list_objects(self) -> dict[str, RemoteObject]:
        if not self.root.exists():
            return {}
        return {p.relative_to(self.root).as_posix(): RemoteObject(p.relative_to(self.root).as_posix(),
                                                                   p.stat().st_size, md5_of(p))
                for p in self.root.rglob("*") if p.is_file()}

    def upload(self, local_path: Path, key: str, content_type: str) -> None:
        target = self.root / key
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(local_path, target)

    def download(self, key: str, local_path: Path) -> None:
        source = self.root / key
        if not source.exists():
            raise StorageError(f"{key} not found in {self.uri}")
        local_path.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, local_path)

    def delete(self, key: str) -> None:
        (self.root / key).unlink(missing_ok=True)
