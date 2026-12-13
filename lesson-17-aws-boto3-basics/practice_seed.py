# Practice mode ONLY: fill the local fake AWS (moto) with sample resources.
# Run: python lesson-17-aws-boto3-basics\practice_seed.py
# It refuses to run against real AWS, so it can never create anything you pay for.

import os

import boto3

if not os.getenv("AWS_ENDPOINT_URL", "").startswith("http://127.0.0.1"):
    raise SystemExit("Refusing to run: AWS_ENDPOINT_URL is not the local practice server. "
                     "This script is only for practice mode (see README).")

REGION = boto3.Session().region_name or "ap-south-1"
AMI = "ami-12c6146b"              # an image id the fake AWS knows

s3 = boto3.client("s3", region_name=REGION)
for name in ("learner-reports-demo", "learner-logs-demo"):
    s3.create_bucket(Bucket=name, CreateBucketConfiguration={"LocationConstraint": REGION})

for region, servers in {REGION: [("web-1", "t3.micro"), ("web-2", "t3.micro"), ("batch", "t3.large")],
                        "us-east-1": [("forgotten-test", "m5.large")]}.items():
    ec2 = boto3.client("ec2", region_name=region)
    for name, itype in servers:
        ec2.run_instances(ImageId=AMI, InstanceType=itype, MinCount=1, MaxCount=1,
                          TagSpecifications=[{"ResourceType": "instance",
                                              "Tags": [{"Key": "Name", "Value": name}]}])
    if region == REGION:                          # stop one, so we have two states
        batch = ec2.describe_instances(Filters=[{"Name": "tag:Name", "Values": ["batch"]}])
        ec2.stop_instances(InstanceIds=[batch["Reservations"][0]["Instances"][0]["InstanceId"]])

iam = boto3.client("iam")
for name in ("app-role", "ci-deploy-role", "lambda-reader-role", "backup-role", "monitoring-role"):
    iam.create_role(RoleName=name, AssumeRolePolicyDocument='{"Version":"2012-10-17","Statement":[]}')

print(f"Practice data ready in {REGION} and us-east-1: 2 buckets, 4 instances, 5 IAM roles")
