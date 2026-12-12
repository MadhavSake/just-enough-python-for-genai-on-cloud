# Lesson 03 - Part 6: Real-world example (Cloud + GenAI)
# Run: python lesson-03-strings\06_real_world_example.py

# --- Cloud: read details from a cloud resource ID (an AWS "ARN") ---
arn = "arn:aws:ec2:ap-south-1:123456789012:instance/i-0abc123def"
arn_parts = arn.split(":")
service = arn_parts[2]                       # ec2
region = arn_parts[3]                        # ap-south-1
instance_id = arn_parts[5].split("/")[1]     # i-0abc123def
print(f"Service: {service} | Region: {region} | Instance: {instance_id}")

# --- Cloud: read a log line ---
log_line = "2026-12-12 10:15:32 ERROR payments-api Timeout connecting to database"
# split into 5 pieces and store them in 5 variables at once (one line, five variables)
log_date, log_time, level, app, message = log_line.split(" ", 4)
print(f"[{level}] {app} at {log_time}: {message}")
print("Needs attention:", "timeout" in message.lower())

# --- Cloud: build a safe resource name from user text ---
user_app_name = "  Payments API  "
env = "PROD"
bucket_name = f"{env.lower()}-{user_app_name.strip().lower().replace(' ', '-')}-logs"
print("Bucket name:", bucket_name)          # prod-payments-api-logs

# --- GenAI: clean an AI answer and check it ---
ai_answer = "   The error is caused by a database TIMEOUT. Restart the connection pool.\n"
clean_answer = ai_answer.strip()
print("AI answer:", clean_answer)
print("Mentions timeout:", "timeout" in clean_answer.lower())
print("Word count:", len(clean_answer.split()))

# --- GenAI: show only a short preview of a long text ---
document = "Python is a popular language for building AI apps on the cloud because it is simple and has great libraries."
preview = document[:40] + "..."
print("Preview:", preview)
