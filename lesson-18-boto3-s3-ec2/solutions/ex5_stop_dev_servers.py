# Lesson 18 - Exercise 5 solution: Stop running DEV servers - with a dry run first
# Run: python lesson-18-boto3-s3-ec2\solutions\ex5_stop_dev_servers.py
# Launches 2 t3.micro test servers (dev + prod), stops only dev, then terminates both. Cost: a few cents.

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

import boto3
from botocore.exceptions import ClientError

import lab

ec2 = boto3.client("ec2", region_name=lab.region())
ssm = boto3.client("ssm", region_name=lab.region())


def running_with_env(env: str) -> list[str]:
    filters = [{"Name": "tag:Environment", "Values": [env]},
               {"Name": f"tag:{lab.TAG_KEY}", "Values": [lab.TAG_VALUE]},
               {"Name": "instance-state-name", "Values": ["running"]}]
    return [i["InstanceId"] for page in ec2.get_paginator("describe_instances").paginate(Filters=filters)
            for r in page["Reservations"] for i in r["Instances"]]


def stop_servers(ids: list[str], dry_run: bool) -> str:
    if not ids:
        return "nothing to stop"
    try:
        ec2.stop_instances(InstanceIds=ids, DryRun=dry_run)
    except ClientError as error:
        if error.response["Error"]["Code"] == "DryRunOperation":   # = "you WOULD be allowed"
            return f"dry run OK - would stop {ids}"
        raise                                                       # e.g. UnauthorizedOperation
    return f"stopped {ids}"


image = ssm.get_parameter(Name="/aws/service/ami-amazon-linux-latest/al2023-ami-kernel-default-x86_64")
launched = []
try:
    for env in ("dev", "prod"):
        response = ec2.run_instances(
            ImageId=image["Parameter"]["Value"], InstanceType="t3.micro", MinCount=1, MaxCount=1,
            TagSpecifications=[{"ResourceType": "instance", "Tags": lab.LEARNER_TAGS + [
                {"Key": "Environment", "Value": env}, {"Key": "Name", "Value": f"ex5-{env}"}]}])
        launched.append(response["Instances"][0]["InstanceId"])
    ec2.get_waiter("instance_running").wait(InstanceIds=launched)
    print(f"Launched test servers: {launched}")

    dev = running_with_env("dev")
    print(f"1) {stop_servers(dev, dry_run=True)}")
    print(f"2) {stop_servers(dev, dry_run=False)}")
    ec2.get_waiter("instance_stopped").wait(InstanceIds=dev)
    print(f"3) still running: dev={running_with_env('dev')}, prod={len(running_with_env('prod'))} server(s)")
finally:
    if launched:
        ec2.terminate_instances(InstanceIds=launched)
        ec2.get_waiter("instance_terminated").wait(InstanceIds=launched)
        print(f"Cleaned up: terminated {launched}")
