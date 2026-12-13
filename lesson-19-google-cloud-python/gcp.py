"""Shared helpers for Lesson 19: project, zone, the lab bucket's name, and the learner label.

The scripts remember the bucket they created in output/state.json, so every
script works on the same bucket and 06_cleanup.py knows what to delete.
"""

import json
import os
import uuid
from pathlib import Path

HERE = Path(__file__).parent
STATE_FILE = HERE / "output" / "state.json"
LABELS = {"created-by": "learner"}             # GCP labels: lowercase keys and values
ZONE = os.getenv("GCP_ZONE", "us-central1-a")  # e2-micro in us-central1 is in the Free Tier
REGION = ZONE.rsplit("-", 1)[0]                # "us-central1-a" -> "us-central1"


def emulator() -> str | None:
    """Practice mode: the local Cloud Storage emulator's address, if it is being used."""
    return os.getenv("STORAGE_EMULATOR_HOST")


def project_id() -> str:
    """Your project: from GOOGLE_CLOUD_PROJECT, or the project saved by gcloud."""
    project = os.getenv("GOOGLE_CLOUD_PROJECT")
    if project:
        return project
    import google.auth
    from google.auth.exceptions import DefaultCredentialsError
    try:
        _, project = google.auth.default()
    except DefaultCredentialsError:
        raise SystemExit("No Google Cloud credentials. Run: gcloud auth application-default login")
    if not project:
        raise SystemExit("No project set. Run: gcloud config set project YOUR_PROJECT_ID")
    return project


def load_state() -> dict:
    if STATE_FILE.exists():
        return json.loads(STATE_FILE.read_text(encoding="utf-8"))
    return {}


def save_state(**values) -> None:
    state = load_state() | values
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
        raise SystemExit("No lab bucket yet. Run 02_buckets.py first.")
    return name


def new_bucket_name() -> str:
    """Bucket names are GLOBAL across all Google Cloud projects, so add a random part."""
    return f"learner-{uuid.uuid4().hex[:12]}"


def human_size(num_bytes: float) -> str:
    for unit in ("B", "KB", "MB", "GB"):
        if num_bytes < 1024:
            return f"{num_bytes:.0f} {unit}" if unit == "B" else f"{num_bytes:.1f} {unit}"
        num_bytes /= 1024
    return f"{num_bytes:.1f} TB"
