# Lesson 04 - Exercise 3 solution: Server inventory
# Run: python lesson-04-lists-tuples\solutions\ex3_server_inventory.py

servers = ["web-1", "web-2", "db-1"]

servers.append("cache-1")       # new server created
servers.remove("web-2")         # server shut down
backup = servers.copy()         # a real copy, not the same list
backup.append("web-3")          # changing the copy does not change servers

print(f"Servers ({len(servers)}): {', '.join(sorted(servers))}")
print(f"Is db-1 running? {'db-1' in servers}")
print(f"Is web-2 running? {'web-2' in servers}")
print(f"Backup list: {backup}")
