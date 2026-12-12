# Lesson 07 - Exercise 4 solution: Tag compliance report
# Run: python lesson-07-dicts-sets\solutions\ex4_tag_compliance.py

REQUIRED_TAGS = {"owner", "env", "cost-center"}

resources = [
    {"id": "i-001", "tags": {"owner": "team-a", "env": "prod", "cost-center": "cc-10"}},
    {"id": "i-002", "tags": {"owner": "team-b"}},
    {"id": "bucket-logs", "tags": {"env": "dev", "cost-center": "cc-20"}},
]

compliant = 0
for r in resources:
    missing = REQUIRED_TAGS - set(r["tags"])
    if missing:
        print(f"{r['id']:<12} MISSING: {', '.join(sorted(missing))}")
    else:
        print(f"{r['id']:<12} OK")
        compliant += 1

print(f"Compliant: {compliant}/{len(resources)}")
