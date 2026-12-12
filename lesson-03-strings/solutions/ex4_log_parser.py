# Lesson 03 - Exercise 4 solution: Log line parser
# Run: python lesson-03-strings\solutions\ex4_log_parser.py

log_line = "2026-12-12 14:02:11 WARNING auth-service Too many login attempts"

parts = log_line.split(" ", 4)
log_date = parts[0]
log_time = parts[1]
level = parts[2]
service = parts[3]
message = parts[4]

print(f"Date    : {log_date}")
print(f"Time    : {log_time}")
print(f"Level   : {level}")
print(f"Service : {service}")
print(f"Message : {message}")
print(f"Year    : {log_date[:4]}")
