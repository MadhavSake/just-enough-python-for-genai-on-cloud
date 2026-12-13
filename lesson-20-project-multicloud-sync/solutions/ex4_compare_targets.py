# Lesson 20 - Exercise 4 solution: Are two backups identical? Compare any two targets
# Run: python lesson-20-project-multicloud-sync\solutions\ex4_compare_targets.py aws gcp [--config file]

import sys

from _setup import config_path

from config_loader import load_config
from targets import make_storage

names = [a for a in sys.argv[1:] if not a.startswith("--") and not a.endswith(".yaml")]
if len(names) != 2:
    raise SystemExit("Usage: ex4_compare_targets.py TARGET_A TARGET_B [--config file]")

config = load_config(config_path())
by_name = {t.name: t for t in config.targets}
a, b = (make_storage(by_name[n], config.base) for n in names)
left, right = a.list_objects(), b.list_objects()

only_left = sorted(set(left) - set(right))
only_right = sorted(set(right) - set(left))
different = sorted(k for k in set(left) & set(right)
                   if left[k].size != right[k].size
                   or (left[k].md5 and right[k].md5 and left[k].md5 != right[k].md5))

print(f"A: {a.uri} ({len(left)} objects)")
print(f"B: {b.uri} ({len(right)} objects)")
print(f"Only in A : {only_left or '-'}")
print(f"Only in B : {only_right or '-'}")
print(f"Different : {different or '-'}")
print("IDENTICAL" if not (only_left or only_right or different) else "NOT identical")
