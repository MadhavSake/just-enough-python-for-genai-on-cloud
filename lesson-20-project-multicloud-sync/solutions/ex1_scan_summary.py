# Lesson 20 - Exercise 1 solution: What will be backed up? Summary by file type + excluded files
# Run: python lesson-20-project-multicloud-sync\solutions\ex1_scan_summary.py

from pathlib import Path

from _setup import config_path

from config_loader import load_config
from sync_engine import scan_folder

config = load_config(config_path())
included = scan_folder(config.source_folder, config.exclude)
everything = [p for p in config.source_folder.rglob("*") if p.is_file()]
excluded = sorted(p.relative_to(config.source_folder).as_posix() for p in everything
                  if p.relative_to(config.source_folder).as_posix() not in included)

by_type: dict[str, list[int]] = {}
for file in included.values():
    ext = Path(file.key).suffix or "(none)"
    entry = by_type.setdefault(ext, [0, 0])
    entry[0] += 1
    entry[1] += file.size

print(f"{'TYPE':<8}{'FILES':>6}{'BYTES':>8}")
for ext, (count, size) in sorted(by_type.items()):
    print(f"{ext:<8}{count:>6}{size:>8}")
print(f"{'TOTAL':<8}{len(included):>6}{sum(f.size for f in included.values()):>8}")
print(f"Excluded: {excluded}")
