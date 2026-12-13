# Lesson 17 - Exercise 4 solution: Turn AWS error codes into helpful messages
# Run: python lesson-17-aws-boto3-basics\solutions\ex4_friendly_errors.py

import boto3
from botocore.exceptions import ClientError, NoCredentialsError, NoRegionError

HINTS = {
    "AccessDenied": "your IAM user lacks a permission for this action - check its policies",
    "UnauthorizedOperation": "your IAM user lacks a permission for this action - check its policies",
    "ExpiredToken": "your login has expired - run: aws login",
    "InvalidInstanceID.NotFound": "no instance with that ID in this region - check the ID and region",
    "InvalidInstanceID.Malformed": "that is not a valid instance ID (it looks like i-0123456789abcdef0)",
    "NoSuchBucket": "no bucket with that name",
    "404": "not found",
    "403": "forbidden - it exists but you can't access it",
}


def safe_call(method, **kwargs):
    """Call a boto3 client method. Return (result, None) or (None, friendly message)."""
    try:
        return method(**kwargs), None
    except ClientError as error:
        code = error.response["Error"]["Code"]
        return None, f"{code}: {HINTS.get(code, error.response['Error']['Message'])}"
    except NoCredentialsError:
        return None, "no credentials - run: aws login"
    except NoRegionError:
        return None, "no region - run: aws configure set region ap-south-1"


ec2 = boto3.client("ec2")
s3 = boto3.client("s3")
tests = [
    ("existing call", ec2.describe_regions, {}),
    ("unknown instance", ec2.describe_instances, {"InstanceIds": ["i-0000000000000dead"]}),
    ("bad instance id", ec2.describe_instances, {"InstanceIds": ["server-1"]}),
    ("missing bucket", s3.head_bucket, {"Bucket": "this-bucket-should-not-exist-17-xyz"}),
]
for label, method, kwargs in tests:
    result, problem = safe_call(method, **kwargs)
    print(f"{label:<17} -> {'OK' if problem is None else problem}")
