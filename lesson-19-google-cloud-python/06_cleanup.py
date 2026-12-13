# Lesson 19 - Part 6: Clean up EVERYTHING this lesson created
# Run: python lesson-19-google-cloud-python\06_cleanup.py          (asks before deleting)
#      python lesson-19-google-cloud-python\06_cleanup.py --yes    (no question)

import sys

from google.api_core import exceptions
from google.cloud import storage

import gcp

project = gcp.project_id()
bucket_name = gcp.load_state().get("bucket")

# VMs with our label, in ALL zones, in one call (skipped in practice mode: no Compute emulator)
vms: list[tuple[str, str]] = []
if not gcp.emulator():
    from google.cloud import compute_v1
    instances = compute_v1.InstancesClient()
    request = compute_v1.AggregatedListInstancesRequest(project=project)
    for zone_path, scoped in instances.aggregated_list(request=request):
        for vm in scoped.instances:
            if vm.labels.get("created-by") == "learner":
                vms.append((zone_path.split("/")[-1], vm.name))      # "zones/us-central1-a" -> zone

print(f"Project  : {project}")
print(f"Bucket   : {bucket_name or '(none)'}")
print(f"VMs      : {vms or '(none)'}")
if not bucket_name and not vms:
    print("Nothing to clean up.")
    raise SystemExit
if "--yes" not in sys.argv and input("Delete all of this? Type 'yes': ").strip().lower() != "yes":
    print("Cancelled - nothing deleted.")
    raise SystemExit

for zone, name in vms:
    instances.delete(project=project, zone=zone, instance=name).result(timeout=300)
    print(f"Deleted VM {name} ({zone})")

if bucket_name:
    client = storage.Client(project=project)
    try:
        bucket = client.get_bucket(bucket_name)
        blobs = list(client.list_blobs(bucket))
        for blob in blobs:                       # a bucket must be empty before it can be deleted
            blob.delete()
        bucket.delete()
        print(f"Deleted {len(blobs)} object(s) and bucket {bucket_name}")
    except exceptions.NotFound:
        print(f"Bucket {bucket_name} was already gone")
    gcp.forget("bucket")
