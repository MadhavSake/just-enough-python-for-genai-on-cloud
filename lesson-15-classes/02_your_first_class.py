# Lesson 15 - Part 2: Writing your own class
# Run: python lesson-15-classes\02_your_first_class.py

class Server:
    """A cloud server."""

    def __init__(self, name: str, cpu: float, region: str = "ap-south-1"):
        # __init__ runs automatically when you create a new Server.
        # self = the new object being built. self.<name> = data stored ON that object.
        self.name = name
        self.cpu = cpu
        self.region = region

# Create objects (also called "instances") - this calls __init__ for you
web = Server("web-1", 45.0)
db = Server("db-1", 92.5, region="us-east-1")

# Each object keeps its OWN data
print(web.name, web.cpu, web.region)      # web-1 45.0 ap-south-1
print(db.name, db.cpu, db.region)         # db-1 92.5 us-east-1

# Attributes can be changed
web.cpu = 61.0
print(web.name, "now at", web.cpu)

print(type(web))                          # <class '__main__.Server'>
print(isinstance(db, Server))             # True

# A list of objects works like a list of dicts (Lesson 07), with nicer syntax:
fleet = [web, db, Server("cache-1", 30.0)]
for s in fleet:
    print(f"{s.name:<8} {s.cpu:>5}%")
# Compare:  server["cpu"]  (dict)   vs   server.cpu  (object)
