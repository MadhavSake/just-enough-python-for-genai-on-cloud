# Lesson 18 - Part 5: An EC2 server's life - launch, stop, terminate
# Run: python lesson-18-boto3-s3-ec2\05_ec2_lifecycle.py
# Cost: one t3.micro for a few minutes - a few cents (from your Free Tier credits).
# The server is ALWAYS terminated at the end, even if something fails.

import time

import boto3

import lab

region = lab.region()
ec2 = boto3.client("ec2", region_name=region)
ssm = boto3.client("ssm", region_name=region)

# The newest Amazon Linux image ID differs per region and changes often - AWS publishes it in SSM
AMI_PARAMETER = "/aws/service/ami-amazon-linux-latest/al2023-ami-kernel-default-x86_64"
image_id = ssm.get_parameter(Name=AMI_PARAMETER)["Parameter"]["Value"]
print(f"Latest Amazon Linux 2023 image in {region}: {image_id}")

started = time.perf_counter()
response = ec2.run_instances(
    ImageId=image_id,
    InstanceType="t3.micro",
    MinCount=1, MaxCount=1,
    TagSpecifications=[{"ResourceType": "instance",
                        "Tags": lab.LEARNER_TAGS + [{"Key": "Name", "Value": "lesson-18-demo"}]}],
)
instance_id = response["Instances"][0]["InstanceId"]
lab.save_state(instance=instance_id)              # so 06_cleanup.py can find it if this script crashes
print(f"Launched {instance_id} (state: {response['Instances'][0]['State']['Name']})")

try:
    # A waiter polls describe_instances for you until the state is reached (or it gives up)
    ec2.get_waiter("instance_running").wait(InstanceIds=[instance_id])
    inst = ec2.describe_instances(InstanceIds=[instance_id])["Reservations"][0]["Instances"][0]
    print(f"Running after {time.perf_counter() - started:.0f}s - private IP {inst.get('PrivateIpAddress')}, "
          f"zone {inst['Placement']['AvailabilityZone']}")

    ec2.stop_instances(InstanceIds=[instance_id])
    ec2.get_waiter("instance_stopped").wait(InstanceIds=[instance_id])
    print("Stopped  (no compute charge now, but its disk still costs a little)")

    ec2.start_instances(InstanceIds=[instance_id])
    ec2.get_waiter("instance_running").wait(InstanceIds=[instance_id])
    print("Started again")
finally:
    ec2.terminate_instances(InstanceIds=[instance_id])    # terminate = delete the server and its disk
    ec2.get_waiter("instance_terminated").wait(InstanceIds=[instance_id])
    lab.forget("instance")
    print(f"Terminated {instance_id} after {time.perf_counter() - started:.0f}s - nothing left running")
