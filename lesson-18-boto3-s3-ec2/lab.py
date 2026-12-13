"""Shared helpers for Lesson 18: the region, the lab bucket's name, and the learner tag.

The scripts remember the bucket they created in output/state.json, so every
script works on the same bucket and 06_cleanup.py knows what to delete.
"""

import json
import uuid
from pathlib import Path

import boto3

HERE = Path(__file__).parent
STATE_FILE = HERE / "output" / "state.json"
TAG_KEY, TAG_VALUE = "CreatedBy", "learner"          # every resource we create gets this tag
LEARNER_TAGS = [{"Key": TAG_KEY, "Value": TAG_VALUE}]


def region() -> str:
    name = boto3.Session().region_name
    if not name:
        raise SystemExit("No region set. Run: aws configure set region ap-south-1")
    return name


def load_state() -> dict:
    if STATE_FILE.exists():
        return json.loads(STATE_FILE.read_text(encoding="utf-8"))
    return {}


def save_state(**values) -> None:
    state = load_state() | values                      # | merges two dicts (new values win)
    STATE_FILE.parent.mkdir(exist_ok=True)
    STATE_FILE.write_text(json.dumps(state, indent=2), encoding="utf-8")


def forget(key: str) -> None:
    state = load_state()
    state.pop(key, None)
    STATE_FILE.parent.mkdir(exist_ok=True)
    STATE_FILE.write_text(json.dumps(state, indent=2), encoding="utf-8")


def bucket_name() -> str:
    name = load_state().get("bucket")
    if not name:
        raise SystemExit("No lab bucket yet. Run 01_buckets.py first.")
    return name


def new_bucket_name() -> str:
    """Bucket names are GLOBAL across all AWS accounts, so add a random part."""
    return f"learner-{uuid.uuid4().hex[:12]}"


def create_bucket(s3, name: str, region_name: str) -> None:
    if region_name == "us-east-1":
        s3.create_bucket(Bucket=name)                  # us-east-1 is the one region with NO LocationConstraint
    else:
        s3.create_bucket(Bucket=name, CreateBucketConfiguration={"LocationConstraint": region_name})


def human_size(num_bytes: float) -> str:
    for unit in ("B", "KB", "MB", "GB"):
        if num_bytes < 1024:
            return f"{num_bytes:.0f} {unit}" if unit == "B" else f"{num_bytes:.1f} {unit}"
        num_bytes /= 1024
    return f"{num_bytes:.1f} TB"
