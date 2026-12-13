# Lesson 19 - Part 1: Are the libraries installed, and can they find your credentials?
# Run: python lesson-19-google-cloud-python\01_check_setup.py
# Makes NO calls to Google Cloud - it only looks at your computer.

import importlib.metadata

import gcp

for package in ("google-cloud-storage", "google-cloud-compute", "google-auth"):
    try:
        print(f"{package:<22}: {importlib.metadata.version(package)}")
    except importlib.metadata.PackageNotFoundError:
        print(f"{package:<22}: MISSING - run: python -m pip install -r requirements.txt")

if gcp.emulator():
    print(f"Practice mode         : Cloud Storage emulator at {gcp.emulator()}")
    print(f"Project               : {gcp.project_id()}  (from GOOGLE_CLOUD_PROJECT)")
    raise SystemExit

import google.auth
from google.auth.exceptions import DefaultCredentialsError

# Application Default Credentials (ADC): the way every Google Cloud library finds credentials
try:
    credentials, project = google.auth.default()
except DefaultCredentialsError:
    raise SystemExit("Credentials          : NOT FOUND - run: gcloud auth application-default login")

print(f"Credentials           : found ({type(credentials).__name__})")
print(f"Project               : {project or 'NOT SET - run: gcloud config set project YOUR_PROJECT_ID'}")
print(f"Zone for this lesson  : {gcp.ZONE}  (region {gcp.REGION})")
