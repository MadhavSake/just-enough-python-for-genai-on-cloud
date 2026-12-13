# Lesson 17 - Exercise 1 solution: A friendly "who am I"
# Run: python lesson-17-aws-boto3-basics\solutions\ex1_who_am_i.py

import boto3


def describe_identity(arn: str) -> str:
    """arn:aws:iam::123456789012:user/learner -> 'IAM user learner'"""
    resource = arn.split(":")[5]                     # 'user/learner', 'root', 'assumed-role/x/y'
    if resource == "root":
        return "ROOT user - please use an IAM user for daily work!"
    kind, _, name = resource.partition("/")
    if kind == "assumed-role":
        role, _, session = name.partition("/")
        return f"role {role} (session {session})"
    return f"IAM {kind} {name}"


identity = boto3.client("sts").get_caller_identity()
account = identity["Account"]
print(f"Account : {'*' * 8}{account[-4:]}")
print(f"You are : {describe_identity(identity['Arn'])}")
print(f"Region  : {boto3.Session().region_name}")

for arn in ("arn:aws:iam::123456789012:root",
            "arn:aws:sts::123456789012:assumed-role/ci-deploy-role/github-run-42"):
    print(f"Test    : {describe_identity(arn)}")
