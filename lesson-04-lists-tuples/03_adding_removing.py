# Lesson 04 - Part 3: Adding and removing items
# Run: python lesson-04-lists-tuples\03_adding_removing.py

servers = ["web-1", "db-1"]

# --- Adding ---
servers.append("cache-1")             # add ONE item at the end
print(servers)                        # ['web-1', 'db-1', 'cache-1']

servers.insert(1, "web-2")            # add at a position
print(servers)                        # ['web-1', 'web-2', 'db-1', 'cache-1']

servers.extend(["queue-1", "queue-2"])  # add MANY items at the end
print(servers)

# --- Removing ---
servers.remove("web-2")               # remove by VALUE (first match)
print(servers)

last = servers.pop()                  # remove the LAST item and give it back
print("Removed:", last)               # queue-2
print(servers)

first = servers.pop(0)                # remove by POSITION
print("Removed:", first)              # web-1
print(servers)

del servers[0]                        # delete by position (gives nothing back)
print(servers)                        # ['cache-1', 'queue-1']

servers.clear()                       # remove everything
print(servers)                        # []
