r"""Step 5: decide WHAT to do (plan), then do it (apply). The plan is pure Python - easy to test.

Run alone: python lesson-20-project-multicloud-sync\sync_engine.py   (a tiny demo)
"""

import mimetypes
from dataclasses import dataclass, field
from fnmatch import fnmatch
from pathlib import Path

from local_storage import md5_of
from storage_base import RemoteObject, Storage


@dataclass
class LocalFile:
    key: str
    path: Path
    size: int
    md5: str


@dataclass
class Plan:
    upload_new: list[str] = field(default_factory=list)
    upload_changed: list[str] = field(default_factory=list)
    unchanged: list[str] = field(default_factory=list)
    delete: list[str] = field(default_factory=list)

    def has_changes(self) -> bool:
        return bool(self.upload_new or self.upload_changed or self.delete)


def scan_folder(folder: Path, exclude: list[str]) -> dict[str, LocalFile]:
    files = {}
    for path in sorted(folder.rglob("*")):
        key = path.relative_to(folder).as_posix()
        if path.is_file() and not any(fnmatch(key, pattern) or fnmatch(path.name, pattern) for pattern in exclude):
            files[key] = LocalFile(key, path, path.stat().st_size, md5_of(path))
    return files


def is_same(local: LocalFile, remote: RemoteObject) -> bool:
    if local.size != remote.size:
        return False
    return remote.md5 is None or remote.md5 == local.md5    # no MD5 from the target: trust the size


def plan_sync(local: dict[str, LocalFile], remote: dict[str, RemoteObject], delete_extra: bool) -> Plan:
    plan = Plan()
    for key, file in local.items():
        if key not in remote:
            plan.upload_new.append(key)
        elif is_same(file, remote[key]):
            plan.unchanged.append(key)
        else:
            plan.upload_changed.append(key)
    if delete_extra:
        plan.delete = sorted(set(remote) - set(local))
    return plan


def apply_plan(storage: Storage, plan: Plan, local: dict[str, LocalFile]) -> int:
    """Upload and delete as planned. Returns bytes uploaded."""
    sent = 0
    for key in plan.upload_new + plan.upload_changed:
        file = local[key]
        content_type = mimetypes.guess_type(file.path.name)[0] or "application/octet-stream"
        storage.upload(file.path, key, content_type)
        sent += file.size
    for key in plan.delete:
        storage.delete(key)
    return sent


if __name__ == "__main__":
    local = {"a.txt": LocalFile("a.txt", Path("a.txt"), 5, "x1"),
             "b.txt": LocalFile("b.txt", Path("b.txt"), 7, "x2"),
             "c.txt": LocalFile("c.txt", Path("c.txt"), 3, "x3")}
    remote = {"a.txt": RemoteObject("a.txt", 5, "x1"),        # same
              "b.txt": RemoteObject("b.txt", 7, "OLD"),       # same size, different content
              "old.txt": RemoteObject("old.txt", 9, "x9")}    # deleted locally
    print(plan_sync(local, remote, delete_extra=False))
    print(plan_sync(local, remote, delete_extra=True))
