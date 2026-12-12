# Lesson 06 - Exercise 4 solution: Server health report
# Run: python lesson-06-loops\solutions\ex4_server_health.py

servers = ["web-1", "web-2", "db-1", "cache-1", "queue-1"]
cpu_values = [55, 91, 82, 30, 96]

critical_count = 0
first_critical = None

for i, (server, cpu) in enumerate(zip(servers, cpu_values), start=1):
    if cpu > 90:
        status = "CRITICAL"
        critical_count += 1
        if first_critical is None:
            first_critical = server
    elif cpu > 75:
        status = "WARNING"
    else:
        status = "OK"
    print(f"{i}. {server:<8} {cpu:>3}%  {status}")

print(f"Critical servers: {critical_count}")
print(f"First critical  : {first_critical}")
