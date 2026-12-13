r"""Step 6: tests - check the tool WITHOUT any cloud, using LocalStorage and temporary folders.

Run: python lesson-20-project-multicloud-sync\test_sync.py
"""

import tempfile
from pathlib import Path

from local_storage import LocalStorage
from storage_base import RemoteObject, Storage
from sync_engine import apply_plan, plan_sync, scan_folder


def test_plan_decides_correctly():
    from sync_engine import LocalFile
    local = {"same.txt": LocalFile("same.txt", Path("same.txt"), 3, "aaa"),
             "edited.txt": LocalFile("edited.txt", Path("edited.txt"), 3, "bbb"),
             "new.txt": LocalFile("new.txt", Path("new.txt"), 1, "ccc")}
    remote = {"same.txt": RemoteObject("same.txt", 3, "aaa"),
              "edited.txt": RemoteObject("edited.txt", 3, "OLD"),
              "gone.txt": RemoteObject("gone.txt", 2, "ddd")}
    plan = plan_sync(local, remote, delete_extra=True)
    assert plan.upload_new == ["new.txt"]
    assert plan.upload_changed == ["edited.txt"]
    assert plan.unchanged == ["same.txt"]
    assert plan.delete == ["gone.txt"]
    assert plan_sync(local, remote, delete_extra=False).delete == []      # never delete unless asked


def test_missing_md5_falls_back_to_size():
    from sync_engine import LocalFile
    local = {"big.bin": LocalFile("big.bin", Path("big.bin"), 10, "abc")}
    assert plan_sync(local, {"big.bin": RemoteObject("big.bin", 10, None)}, False).unchanged == ["big.bin"]
    assert plan_sync(local, {"big.bin": RemoteObject("big.bin", 11, None)}, False).upload_changed == ["big.bin"]


def test_full_sync_with_local_storage():
    with tempfile.TemporaryDirectory() as tmp:            # deleted automatically afterwards
        source, backup = Path(tmp, "source"), Path(tmp, "backup")
        (source / "docs").mkdir(parents=True)
        (source / "docs" / "a.md").write_text("hello")
        (source / "notes.tmp").write_text("ignore me")
        storage = LocalStorage(backup, "kb/")

        local = scan_folder(source, exclude=["*.tmp"])
        assert list(local) == ["docs/a.md"]
        apply_plan(storage, plan_sync(local, storage.list_objects(), False), local)
        assert (backup / "kb" / "docs" / "a.md").read_text() == "hello"

        second = plan_sync(local, storage.list_objects(), False)        # nothing changed: nothing to do
        assert not second.has_changes()

        (source / "docs" / "a.md").write_text("HELLO")                  # same size, new content
        third = plan_sync(scan_folder(source, ["*.tmp"]), storage.list_objects(), False)
        assert third.upload_changed == ["docs/a.md"]


def test_storage_contract():
    try:
        Storage()                                         # an abstract class can't be created
    except TypeError:
        pass
    else:
        raise AssertionError("Storage() should fail")


if __name__ == "__main__":
    tests = [value for name, value in dict(globals()).items() if name.startswith("test_")]
    for test in tests:
        test()
        print(f"PASS {test.__name__}")
    print(f"{len(tests)} tests passed")
