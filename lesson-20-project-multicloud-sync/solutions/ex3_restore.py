# Lesson 20 - Exercise 3 solution: Restore a backup and prove it matches the source
# Run: python lesson-20-project-multicloud-sync\solutions\ex3_restore.py [target-name]   (default: local-copy)

import sys

from _setup import PROJECT, config_path

from config_loader import load_config
from local_storage import md5_of
from sync_engine import scan_folder
from targets import make_storage

config = load_config(config_path())
name = next((a for a in sys.argv[1:] if not a.startswith("--") and not a.endswith(".yaml")), "local-copy")
target = next((t for t in config.targets if t.name == name), None)
if target is None or not target.enabled:
    raise SystemExit(f"No enabled target named {name!r}")

storage = make_storage(target, config.base)
restore_to = PROJECT / "output" / "restore" / name
objects = storage.list_objects()
for key in objects:
    storage.download(key, restore_to / key)
print(f"Restored {len(objects)} file(s) from {storage.uri} to output/restore/{name}/")

source = scan_folder(config.source_folder, config.exclude)
problems = [key for key, file in source.items()
            if not (restore_to / key).exists() or md5_of(restore_to / key) != file.md5]
print("Verify: all files match the source (MD5)" if not problems else f"Verify: DIFFERENT or missing: {problems}")
