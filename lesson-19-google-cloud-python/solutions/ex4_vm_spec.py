# Lesson 19 - Exercise 4 solution: Build and check a VM spec - without creating anything
# Run: python lesson-19-google-cloud-python\solutions\ex4_vm_spec.py
# Works offline: it only builds the request object and checks it.

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from google.cloud import compute_v1

ALLOWED_TYPES = {"e2-micro", "e2-small"}
LABEL_KEY = re.compile(r"^[a-z][a-z0-9_-]{0,62}$")      # starts with a lowercase letter, max 63
LABEL_VALUE = re.compile(r"^[a-z0-9_-]{0,63}$")
VM_NAME = re.compile(r"^[a-z]([-a-z0-9]{0,61}[a-z0-9])?$")


def problems_in(name: str, machine_type: str, labels: dict) -> list[str]:
    problems = []
    if not VM_NAME.match(name):
        problems.append(f"bad VM name {name!r} (lowercase letters, digits and -, start with a letter)")
    if machine_type not in ALLOWED_TYPES:
        problems.append(f"machine type {machine_type} not allowed (use {sorted(ALLOWED_TYPES)})")
    for key, value in labels.items():
        if not LABEL_KEY.match(key):
            problems.append(f"bad label key {key!r}")
        if not LABEL_VALUE.match(value):
            problems.append(f"bad label value {value!r} for {key}")
    if "owner" not in labels:
        problems.append("missing required label 'owner'")
    return problems


def build_vm(name: str, zone: str, machine_type: str, image_link: str, labels: dict) -> compute_v1.Instance:
    problems = problems_in(name, machine_type, labels)
    if problems:
        raise ValueError("; ".join(problems))
    return compute_v1.Instance(
        name=name,
        machine_type=f"zones/{zone}/machineTypes/{machine_type}",
        labels=labels,
        disks=[compute_v1.AttachedDisk(boot=True, auto_delete=True,
               initialize_params=compute_v1.AttachedDiskInitializeParams(source_image=image_link, disk_size_gb=10))],
        network_interfaces=[compute_v1.NetworkInterface(network="global/networks/default")],
    )


IMAGE = "projects/debian-cloud/global/images/family/debian-12"
vm = build_vm("report-worker-1", "us-central1-a", "e2-micro", IMAGE, {"owner": "alex", "env": "dev"})
print(f"OK: {vm.name}, {vm.machine_type}, labels {dict(vm.labels)}, disk {vm.disks[0].initialize_params.disk_size_gb} GB")

for args in [("Report_Worker", "e2-micro", {"owner": "alex"}),
             ("gpu-box", "a2-highgpu-1g", {"Owner": "Alex"})]:
    try:
        build_vm(args[0], "us-central1-a", args[1], IMAGE, args[2])
    except ValueError as error:
        print(f"Rejected {args[0]}: {error}")
