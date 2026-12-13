# Lesson 20 - Exercise 5 solution: A safety guard against "sync deleted my whole backup"
# Run: python lesson-20-project-multicloud-sync\solutions\ex5_delete_guard.py
# Works offline with temporary folders.

import tempfile
from pathlib import Path

import _setup  # adds the project folder to sys.path, so the imports below work

from local_storage import LocalStorage
from sync_engine import Plan, apply_plan, plan_sync, scan_folder


class SafetyError(Exception):
    """The plan looks dangerous - refuse to run it."""


def check_plan(plan: Plan, remote_count: int, local_count: int, max_delete_ratio: float = 0.5) -> None:
    if plan.delete and local_count == 0:
        raise SafetyError(f"source is EMPTY but the plan deletes {len(plan.delete)} file(s) - wrong folder?")
    if remote_count and len(plan.delete) / remote_count > max_delete_ratio:
        raise SafetyError(f"plan deletes {len(plan.delete)} of {remote_count} remote files "
                          f"(more than {max_delete_ratio:.0%}) - refusing")


def safe_sync(source: Path, storage: LocalStorage) -> str:
    local = scan_folder(source, [])
    remote = storage.list_objects()
    plan = plan_sync(local, remote, delete_extra=True)
    try:
        check_plan(plan, len(remote), len(local))
    except SafetyError as error:
        return f"BLOCKED: {error}"
    apply_plan(storage, plan, local)
    return f"OK: +{len(plan.upload_new)} ~{len(plan.upload_changed)} -{len(plan.delete)}"


with tempfile.TemporaryDirectory() as tmp:
    source, backup = Path(tmp, "src"), LocalStorage(Path(tmp, "backup"))
    source.mkdir()
    for i in range(4):
        (source / f"doc{i}.md").write_text(f"document {i}")

    print(f"1) first backup          -> {safe_sync(source, backup)}")
    (source / "doc3.md").unlink()
    print(f"2) one file removed      -> {safe_sync(source, backup)}")
    print(f"3) wrong (empty) folder  -> {safe_sync(Path(tmp, 'empty-dir-by-mistake'), backup)}")
    for name in ("doc0.md", "doc1.md"):
        (source / name).unlink()
    print(f"4) most files removed    -> {safe_sync(source, backup)}")
    print(f"Backup still has {len(backup.list_objects())} file(s)")
