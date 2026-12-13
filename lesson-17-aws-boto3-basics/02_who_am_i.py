# Lesson 17 - Part 2: Your first AWS call - "who am I?"
# Run: python lesson-17-aws-boto3-basics\02_who_am_i.py
# STS GetCallerIdentity is free and needs no permissions - the "hello world" of AWS.

import boto3

sts = boto3.client("sts")                  # a client for one AWS service (Lesson 15: an object)
response = sts.get_caller_identity()       # one method = one AWS API call

print(type(response))                      # <class 'dict'> - every response is a dict
print(f"Account : {response['Account']}")
print(f"User ARN: {response['Arn']}")
print(f"User ID : {response['UserId']}")

# Every response also has metadata about the HTTP call itself
meta = response["ResponseMetadata"]
print(f"HTTP {meta['HTTPStatusCode']}, request id {meta['RequestId']}")

# An ARN (Amazon Resource Name) is AWS's full name for anything:
#   arn:aws:iam::123456789012:user/learner
#   arn:partition:service:region:account:resource
parts = response["Arn"].split(":")
print(f"Service = {parts[2]}, resource = {parts[5]}")
