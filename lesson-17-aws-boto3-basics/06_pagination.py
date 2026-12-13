# Lesson 17 - Part 6: Pagination - getting ALL the results, not just the first page
# Run: python lesson-17-aws-boto3-basics\06_pagination.py

import boto3

iam = boto3.client("iam")

# Many AWS APIs return results in pages (e.g. max 100 items per call).
# One call = one page. Here we ask for tiny pages (2 items) to SEE it happen.
first = iam.list_roles(MaxItems=2)
print(f"One call    : {len(first['Roles'])} roles, more pages? {first['IsTruncated']}")

# The manual way: keep calling with the marker until IsTruncated is False
roles, kwargs = [], {"MaxItems": 2}
while True:
    page = iam.list_roles(**kwargs)
    roles += page["Roles"]
    if not page["IsTruncated"]:
        break
    kwargs["Marker"] = page["Marker"]
print(f"Manual loop : {len(roles)} roles")

# The easy way: a paginator does that loop for you
paginator = iam.get_paginator("list_roles")
pages = 0
names = []
for page in paginator.paginate(PaginationConfig={"PageSize": 2}):
    pages += 1
    names += [role["RoleName"] for role in page["Roles"]]
print(f"Paginator   : {len(names)} roles in {pages} pages")
for name in sorted(names)[:5]:
    print(f"  {name}")

# Does this operation need a paginator? Ask the client:
print(f"Can paginate describe_instances? {boto3.client('ec2').can_paginate('describe_instances')}")
