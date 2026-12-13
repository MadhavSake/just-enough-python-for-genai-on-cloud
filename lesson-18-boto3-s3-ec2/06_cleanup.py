# Lesson 18 - Part 6: Clean up EVERYTHING this lesson created
# Run: python lesson-18-boto3-s3-ec2\06_cleanup.py          (asks before deleting)
#      python lesson-18-boto3-s3-ec2\06_cleanup.py --yes    (no question)

import sys

import boto3
from botocore.exceptions import ClientError

import lab

region = lab.region()
s3 = boto3.client("s3", region_name=region)
ec2 = boto3.client("ec2", region_name=region)

# Find what is left: the lab bucket + any learner instance that is not terminated
bucket = lab.load_state().get("bucket")
filters = [{"Name": f"tag:{lab.TAG_KEY}", "Values": [lab.TAG_VALUE]},
           {"Name": "instance-state-name", "Values": ["pending", "running", "stopping", "stopped"]}]
instances = [i["InstanceId"] for page in ec2.get_paginator("describe_instances").paginate(Filters=filters)
             for r in page["Reservations"] for i in r["Instances"]]

print(f"Region   : {region}")
print(f"Bucket   : {bucket or '(none)'}")
print(f"Instances: {instances or '(none)'}")
if not bucket and not instances:
    print("Nothing to clean up.")
    raise SystemExit
if "--yes" not in sys.argv and input("Delete all of this? Type 'yes': ").strip().lower() != "yes":
    print("Cancelled - nothing deleted.")
    raise SystemExit

if instances:
    ec2.terminate_instances(InstanceIds=instances)
    ec2.get_waiter("instance_terminated").wait(InstanceIds=instances)
    print(f"Terminated {len(instances)} instance(s)")

if bucket:
    # A bucket must be EMPTY before it can be deleted. delete_objects takes up to 1,000 keys per call.
    deleted = 0
    try:
        for page in s3.get_paginator("list_objects_v2").paginate(Bucket=bucket):
            keys = [{"Key": obj["Key"]} for obj in page.get("Contents", [])]
            if keys:
                s3.delete_objects(Bucket=bucket, Delete={"Objects": keys, "Quiet": True})
                deleted += len(keys)
        s3.delete_bucket(Bucket=bucket)
        print(f"Deleted {deleted} object(s) and bucket {bucket}")
    except ClientError as error:
        if error.response["Error"]["Code"] != "NoSuchBucket":
            raise
        print(f"Bucket {bucket} was already gone")
    lab.forget("bucket")
