# Lesson 07 - Exercise 2 solution: Unique and shared tags
# Run: python lesson-07-dicts-sets\solutions\ex2_unique_tags.py

server_a_tags = ["prod", "web", "nginx", "prod", "public", "web"]
server_b_tags = ["prod", "db", "postgres", "private", "db"]

a = set(server_a_tags)
b = set(server_b_tags)

print(f"Server A unique tags : {sorted(a)} ({len(a)})")
print(f"Server B unique tags : {sorted(b)} ({len(b)})")
print(f"Shared tags          : {sorted(a & b)}")
print(f"Only on A            : {sorted(a - b)}")
print(f"All tags             : {sorted(a | b)}")
