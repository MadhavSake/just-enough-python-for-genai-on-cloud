# Lesson 18 - Part 1: Create your lab bucket
# Run: python lesson-18-boto3-s3-ec2\01_buckets.py
# Creates ONE private bucket and remembers its name in output/state.json.

import boto3
from botocore.exceptions import ClientError

import lab

region = lab.region()
s3 = boto3.client("s3", region_name=region)

name = lab.load_state().get("bucket")
if name:
    print(f"Lab bucket already exists: {name}")
else:
    name = lab.new_bucket_name()
    try:
        lab.create_bucket(s3, name, region)
    except ClientError as error:
        raise SystemExit(f"Could not create bucket: {error.response['Error']['Code']}")
    lab.save_state(bucket=name, region=region)
    print(f"Created bucket: {name} in {region}")

# Tag it, so you (and cost reports) know who made it
s3.put_bucket_tagging(Bucket=name, Tagging={"TagSet": lab.LEARNER_TAGS})

# New buckets are private: "Block Public Access" is on by default. Let's prove it.
try:
    block = s3.get_public_access_block(Bucket=name)["PublicAccessBlockConfiguration"]
    print(f"Block public access: {all(block.values())}  {block}")
except ClientError as error:
    print(f"Block public access: not reported here ({error.response['Error']['Code']})")

location = s3.get_bucket_location(Bucket=name)["LocationConstraint"] or "us-east-1"
print(f"Bucket region: {location}")

mine = [b["Name"] for b in s3.list_buckets()["Buckets"] if b["Name"].startswith("learner-")]
print(f"Your learner buckets: {mine}")
