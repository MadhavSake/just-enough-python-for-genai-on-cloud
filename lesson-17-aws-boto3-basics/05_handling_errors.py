# Lesson 17 - Part 5: When AWS says no - handling errors
# Run: python lesson-17-aws-boto3-basics\05_handling_errors.py

import boto3
from botocore.exceptions import ClientError, ParamValidationError

ec2 = boto3.client("ec2")
s3 = boto3.client("s3")

# 1) ClientError: AWS received the request and refused it.
#    The useful part is the error CODE - compare codes, never the message text.
try:
    ec2.describe_instances(InstanceIds=["i-0000000000000dead"])
except ClientError as error:
    code = error.response["Error"]["Code"]
    print(f"Code   : {code}")
    print(f"Message: {error.response['Error']['Message']}")
    print(f"HTTP   : {error.response['ResponseMetadata']['HTTPStatusCode']}")


def bucket_status(name: str) -> str:
    """Turn the most common error codes into plain words."""
    try:
        s3.head_bucket(Bucket=name)
        return "exists and you can use it"
    except ClientError as error:
        code = error.response["Error"]["Code"]
        if code in ("404", "NoSuchBucket"):
            return "does not exist"
        if code in ("403", "AccessDenied"):
            return "exists but belongs to someone else (or you lack permission)"
        raise                                    # anything unexpected: don't hide it


print(f"Bucket 'this-bucket-should-not-exist-17-xyz': {bucket_status('this-bucket-should-not-exist-17-xyz')}")

# 2) ParamValidationError: boto3 stops you BEFORE anything is sent to AWS
try:
    ec2.describe_instances(InstanceIds="i-0000000000000dead")      # a string, not a list
except ParamValidationError as error:
    print(f"ParamValidationError: {error}")
