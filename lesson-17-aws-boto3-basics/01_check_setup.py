# Lesson 17 - Part 1: Is boto3 installed, and can it find your credentials?
# Run: python lesson-17-aws-boto3-basics\01_check_setup.py
# This script makes NO calls to AWS - it only looks at your computer.

import os

try:
    import boto3
    import botocore
except ModuleNotFoundError:
    raise SystemExit("boto3 is not installed. Run: python -m pip install -r requirements.txt")

print(f"boto3    : {boto3.__version__}")
print(f"botocore : {botocore.__version__}")
try:
    import awscrt
    print(f"awscrt   : {awscrt.__version__}  (needed for 'aws login' credentials)")
except ModuleNotFoundError:
    print("awscrt   : MISSING - run: python -m pip install \"boto3[crt]\"")

# A Session holds your settings: which credentials, which region
session = boto3.Session()
print(f"Profile  : {session.profile_name}")
print(f"Region   : {session.region_name or 'NOT SET - run: aws configure set region ap-south-1'}")

credentials = session.get_credentials()     # finds them, but doesn't send them anywhere
if credentials is None:
    print("Creds    : NOT FOUND - run: aws login")
else:
    # .method says WHERE boto3 found them. Never print the keys themselves!
    print(f"Creds    : found (source: {credentials.method})")

if os.getenv("AWS_ENDPOINT_URL"):
    print(f"Endpoint : {os.getenv('AWS_ENDPOINT_URL')}  <- practice mode, not real AWS")
