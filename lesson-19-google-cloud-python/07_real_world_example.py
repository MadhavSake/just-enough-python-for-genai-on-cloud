# Lesson 19 - Part 7: Real-world example - a project inventory, saved to Cloud Storage
# Run: python lesson-19-google-cloud-python\07_real_world_example.py
# Read-only, except one small JSON report uploaded to your lab bucket.

import json
from datetime import datetime, timezone

from google.cloud import storage

import gcp

project = gcp.project_id()
client = storage.Client(project=project)


def bucket_summary(bucket) -> dict:
    summary = {
        "name": bucket.name,
        "location": bucket.location,
        "storage_class": bucket.storage_class,
        "public_access_prevention": bucket.iam_configuration.public_access_prevention,
        "labels": dict(bucket.labels or {}),
    }
    if bucket.name.startswith("learner-"):          # sizing means listing every object - only our buckets
        blobs = list(client.list_blobs(bucket))
        summary["objects"] = len(blobs)
        summary["size"] = gcp.human_size(sum(b.size for b in blobs))
    return summary


def all_vms() -> list[dict]:
    """Every VM in every zone - ONE paged call, unlike AWS's region-by-region loop."""
    from google.cloud import compute_v1
    request = compute_v1.AggregatedListInstancesRequest(project=project)
    found = []
    for zone_path, scoped in compute_v1.InstancesClient().aggregated_list(request=request):
        for vm in scoped.instances:
            found.append({"zone": zone_path.split("/")[-1], "name": vm.name, "status": vm.status,
                          "machine_type": vm.machine_type.split("/")[-1], "labels": dict(vm.labels)})
    return found


buckets = [bucket_summary(b) for b in client.list_buckets()]
print(f"Project {project}: {len(buckets)} bucket(s)")
for b in buckets:
    extra = f", {b['objects']} objects, {b['size']}" if "objects" in b else ""
    print(f"  {b['name']:<30} {b['location']:<12} {b['storage_class']:<9} public={b['public_access_prevention']}{extra}")

if gcp.emulator():
    vms, note = [], "skipped - no Compute Engine emulator"
else:
    vms, note = all_vms(), ""
running = [vm for vm in vms if vm["status"] == "RUNNING"]
print(f"VMs: {len(vms)} total, {len(running)} running {note}".rstrip())
for vm in running:
    print(f"  RUNNING (costs money): {vm['zone']} {vm['name']} {vm['machine_type']}")

now = datetime.now(timezone.utc)
report = {"project": project, "generated_utc": now.isoformat(timespec="seconds"),
          "buckets": buckets, "vms": vms}
blob = client.bucket(gcp.bucket_name()).blob(f"inventory/{now:%Y/%m/%d}/inventory-{now:%H%M%S}.json")
blob.upload_from_string(json.dumps(report, indent=2), content_type="application/json")
print(f"Saved report: gs://{blob.bucket.name}/{blob.name}")
