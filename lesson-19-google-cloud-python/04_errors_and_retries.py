# Lesson 19 - Part 4: Errors, retries and "don't overwrite" uploads
# Run: python lesson-19-google-cloud-python\04_errors_and_retries.py

from google.api_core import exceptions
from google.cloud import storage
from google.cloud.storage.retry import DEFAULT_RETRY

import gcp

client = storage.Client(project=gcp.project_id())
bucket = client.bucket(gcp.bucket_name())

# 1) Google Cloud errors are exception CLASSES named after the HTTP status - catch them by class
try:
    bucket.blob("does/not/exist.txt").download_as_text()
except exceptions.NotFound as error:
    print(f"NotFound   : HTTP {error.code}")

try:
    client.get_bucket("learner-this-bucket-does-not-exist-19")
except exceptions.NotFound:
    print("NotFound   : that bucket does not exist")

# 2) Often easier: ask first
print(f"exists()   : {bucket.blob('notes/runbook.md').exists()} / {bucket.blob('nope.txt').exists()}")

# 3) The families, from most specific to most general
print(f"NotFound is a ClientError?    {issubclass(exceptions.NotFound, exceptions.ClientError)}")
print(f"ClientError is a GoogleAPICallError? {issubclass(exceptions.ClientError, exceptions.GoogleAPICallError)}")

# 4) Retries and timeouts: every call accepts them. Storage retries safe calls by default;
#    here we give one call a 30-second total budget and a 10-second timeout per attempt.
blob = bucket.get_blob("reports/latest.json", retry=DEFAULT_RETRY.with_timeout(30), timeout=10)
print(f"With retry : got {blob.name}")

# 5) Upload ONLY if the object doesn't exist yet: if_generation_match=0
#    (every object version has a "generation" number; 0 means "no object yet")
safe = bucket.blob("reports/final.json")
safe.upload_from_string('{"version": 1}', content_type="application/json", if_generation_match=0)
try:
    bucket.blob("reports/final.json").upload_from_string('{"version": 2}', if_generation_match=0)
except exceptions.PreconditionFailed:
    print("Second upload: rejected (412 PreconditionFailed) - the first version is safe")
else:
    print("Second upload: accepted - the practice emulator ignores preconditions; real Cloud Storage rejects it"
          if gcp.emulator() else "Second upload: accepted?! (unexpected)")
