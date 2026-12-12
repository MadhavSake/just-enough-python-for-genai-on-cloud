# Lesson 05 - Exercise 3 solution: Server resource alert
# Run: python lesson-05-if-else\solutions\ex3_resource_alert.py

server = "db-1"
cpu = 87.5
disk = 92.0

if cpu > 90:
    cpu_status = "CRITICAL"
elif cpu > 75:
    cpu_status = "WARNING"
else:
    cpu_status = "OK"

if disk > 90:
    disk_status = "CRITICAL"
elif disk > 75:
    disk_status = "WARNING"
else:
    disk_status = "OK"

print(f"{server} CPU  : {cpu}% -> {cpu_status}")
print(f"{server} Disk : {disk}% -> {disk_status}")

if cpu_status == "CRITICAL" or disk_status == "CRITICAL":
    print("Action: page the on-call engineer")
elif cpu_status == "WARNING" or disk_status == "WARNING":
    print("Action: create a ticket")
else:
    print("Action: none")
