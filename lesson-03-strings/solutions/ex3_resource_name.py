# Lesson 03 - Exercise 3 solution: Cloud resource name
# Run: python lesson-03-strings\solutions\ex3_resource_name.py

app_name = "  Payments API  "
env = "PROD"

clean_app = app_name.strip().lower().replace(" ", "-")
bucket_name = f"{env.lower()}-{clean_app}-bucket"

print(f"Bucket name: {bucket_name}")
print(f"Length: {len(bucket_name)}")
print(f"Is production: {bucket_name.startswith('prod')}")
