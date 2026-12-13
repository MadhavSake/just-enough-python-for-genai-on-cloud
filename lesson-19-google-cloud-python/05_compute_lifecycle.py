# Lesson 19 - Part 5: A Compute Engine VM's life - create, stop, start, delete
# Run: python lesson-19-google-cloud-python\05_compute_lifecycle.py
# Needs a REAL Google Cloud project (there is no local emulator for Compute Engine).
# Cost: one e2-micro in us-central1 for a few minutes - covered by the Free Tier / free credit.
# The VM is ALWAYS deleted at the end, even if something fails.

import time

from google.cloud import compute_v1

import gcp

if gcp.emulator():
    raise SystemExit("Compute Engine has no local emulator - run this part with a real project.")

project, zone = gcp.project_id(), gcp.ZONE
instances = compute_v1.InstancesClient()
images = compute_v1.ImagesClient()

# The newest Debian image - never hard-code image names, they change with every update
image = images.get_from_family(project="debian-cloud", family="debian-12")
print(f"Latest Debian 12 image: {image.name}")

name = f"lesson-19-demo-{int(time.time())}"
instance = compute_v1.Instance(
    name=name,
    machine_type=f"zones/{zone}/machineTypes/e2-micro",
    labels=gcp.LABELS,
    disks=[compute_v1.AttachedDisk(
        boot=True,
        auto_delete=True,                          # delete the disk together with the VM
        initialize_params=compute_v1.AttachedDiskInitializeParams(
            source_image=image.self_link,
            disk_size_gb=10,
            disk_type=f"zones/{zone}/diskTypes/pd-standard",
        ),
    )],
    # The "default" network, and no access_configs = no public IP address
    network_interfaces=[compute_v1.NetworkInterface(network="global/networks/default")],
)

started = time.perf_counter()
operation = instances.insert(project=project, zone=zone, instance_resource=instance)
gcp.save_state(instance=name)                      # so 06_cleanup.py can find it if this crashes
operation.result(timeout=300)                      # an "operation" = a long job; result() waits for it
print(f"Created {name} in {zone} after {time.perf_counter() - started:.0f}s")

try:
    vm = instances.get(project=project, zone=zone, instance=name)
    print(f"Status {vm.status}, internal IP {vm.network_interfaces[0].network_i_p}")

    instances.stop(project=project, zone=zone, instance=name).result(timeout=300)
    print(f"Status {instances.get(project=project, zone=zone, instance=name).status} "
          "(no CPU/RAM charge now, the disk still costs a little)")

    instances.start(project=project, zone=zone, instance=name).result(timeout=300)
    print(f"Status {instances.get(project=project, zone=zone, instance=name).status} again")
finally:
    instances.delete(project=project, zone=zone, instance=name).result(timeout=300)
    gcp.forget("instance")
    print(f"Deleted {name} after {time.perf_counter() - started:.0f}s - nothing left running")
