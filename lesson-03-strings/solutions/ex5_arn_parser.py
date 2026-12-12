# Lesson 03 - Exercise 5 solution: Cloud ARN parser with masked account ID
# Run: python lesson-03-strings\solutions\ex5_arn_parser.py

arn = "arn:aws:ec2:ap-south-1:123456789012:instance/i-0abc123def"

parts = arn.split(":")
service = parts[2]
region = parts[3]
account_id = parts[4]
resource = parts[5]                          # instance/i-0abc123def
resource_type = resource.split("/")[0]       # instance
resource_id = resource.split("/")[1]         # i-0abc123def

# Hide the account ID except the last 4 digits
masked_account = "*" * (len(account_id) - 4) + account_id[-4:]

print(f"Service  : {service.upper()}")
print(f"Region   : {region}")
print(f"Account  : {masked_account}")
print(f"Resource : {resource_type} -> {resource_id}")
