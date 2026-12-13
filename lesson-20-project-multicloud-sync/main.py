r"""Project #3: back up a folder to several places - a local folder, S3 and Cloud Storage.

Run:  python lesson-20-project-multicloud-sync\main.py                 (DRY RUN - shows the plan only)
      python lesson-20-project-multicloud-sync\main.py --apply         (really upload / delete)
      python lesson-20-project-multicloud-sync\main.py --target aws    (only one target)
      python lesson-20-project-multicloud-sync\main.py --config other.yaml
"""

import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

from config_loader import ConfigError, load_config
from storage_base import StorageError
from sync_engine import apply_plan, plan_sync, scan_folder
from targets import make_storage

HERE = Path(__file__).parent


def option_value(args: list[str], name: str) -> str | None:
    """--target aws -> 'aws'"""
    if name in args and args.index(name) + 1 < len(args):
        return args[args.index(name) + 1]
    return None


def main(args: list[str]) -> int:
    apply = "--apply" in args
    only = option_value(args, "--target")
    try:
        config = load_config(Path(option_value(args, "--config") or HERE / "config.yaml"))
    except ConfigError as error:
        print(f"Config error: {error}")
        return 1

    local = scan_folder(config.source_folder, config.exclude)
    print(f"== Multi-cloud sync ({'APPLY' if apply else 'DRY RUN - nothing will change'}) ==")
    print(f"Source : {config.source_folder.name}/ - {len(local)} files, "
          f"{sum(f.size for f in local.values())} bytes (excluding {config.exclude})")

    results, failed = [], 0
    for target in config.targets:
        if not target.enabled or (only and target.name != only):
            continue
        started = time.perf_counter()
        try:
            storage = make_storage(target, config.base)
            plan = plan_sync(local, storage.list_objects(), config.delete_extra)
            sent = apply_plan(storage, plan, local) if apply and plan.has_changes() else 0
        except StorageError as error:                   # one broken target must not stop the others
            failed += 1
            print(f"\n[{target.name}] FAILED: {error}")
            results.append({"target": target.name, "status": "failed", "error": str(error)})
            continue
        status = "applied" if apply else "planned"
        print(f"\n[{target.name}] {storage.uri}")
        print(f"  new {len(plan.upload_new)}, changed {len(plan.upload_changed)}, "
              f"unchanged {len(plan.unchanged)}, delete {len(plan.delete)}  ({status}, {time.perf_counter() - started:.1f}s)")
        for key in plan.upload_new:
            print(f"  + {key}")
        for key in plan.upload_changed:
            print(f"  ~ {key}")
        for key in plan.delete:
            print(f"  - {key}")
        results.append({"target": target.name, "uri": storage.uri, "status": status, "bytes_uploaded": sent,
                        "new": plan.upload_new, "changed": plan.upload_changed, "deleted": plan.delete,
                        "unchanged": len(plan.unchanged)})

    if not results:
        print(f"No enabled target named {only!r}." if only else "No enabled targets.")
        return 1
    report = HERE / "output" / "sync-report.json"
    report.parent.mkdir(exist_ok=True)
    report.write_text(json.dumps({"time_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                                  "applied": apply, "targets": results}, indent=2), encoding="utf-8")
    if not apply and any(r.get("new") or r.get("changed") or r.get("deleted") for r in results):
        print("\nDry run only. Run again with --apply to make these changes.")
    print(f"Report : output/{report.name}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
