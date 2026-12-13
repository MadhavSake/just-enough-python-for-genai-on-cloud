# Lesson 19 - Part 2: Create your lab bucket in Cloud Storage
# Run: python lesson-19-google-cloud-python\02_buckets.py

from google.api_core import exceptions
from google.cloud import storage

import gcp

client = storage.Client(project=gcp.project_id())     # a client object, like boto3.client("s3")

name = gcp.load_state().get("bucket")
if name:
    print(f"Lab bucket already exists: {name}")
else:
    name = gcp.new_bucket_name()
    bucket = client.bucket(name)                      # a LOCAL object - nothing is sent yet
    bucket.labels = gcp.LABELS
    bucket.iam_configuration.uniform_bucket_level_access_enabled = True   # access only via IAM
    bucket.iam_configuration.public_access_prevention = "enforced"        # can never be made public
    try:
        client.create_bucket(bucket, location=gcp.REGION.upper())        # now it is created
    except exceptions.Conflict:
        raise SystemExit(f"Name {name} is taken - run the script again for a new random name")
    gcp.save_state(bucket=name)
    print(f"Created bucket: {name}")

bucket = client.get_bucket(name)                      # fetch its current settings from Google Cloud
print(f"Location      : {bucket.location}")
print(f"Storage class : {bucket.storage_class}")
print(f"Labels        : {bucket.labels}")
print(f"Public access : {bucket.iam_configuration.public_access_prevention}")

mine = [b.name for b in client.list_buckets(prefix="learner-")]   # the iterator pages for you
print(f"Your learner buckets: {mine}")
