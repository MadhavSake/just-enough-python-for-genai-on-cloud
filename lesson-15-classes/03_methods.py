# Lesson 15 - Part 3: Methods - actions that belong to an object
# Run: python lesson-15-classes\03_methods.py

class Server:
    HOURS_PER_MONTH = 730          # class attribute: shared by ALL servers

    def __init__(self, name: str, cpu: float, price_per_hour: float):
        self.name = name
        self.cpu = cpu
        self.price_per_hour = price_per_hour
        self.running = True

    # A method is a function inside the class. Its first parameter is always self.
    def status(self) -> str:
        if not self.running:
            return "STOPPED"
        return "CRITICAL" if self.cpu > 90 else "OK"

    def monthly_cost(self) -> float:
        return self.price_per_hour * self.HOURS_PER_MONTH if self.running else 0.0

    def stop(self) -> None:
        self.running = False        # a method can CHANGE the object's data

    # __str__ controls what print() shows
    def __str__(self) -> str:
        return f"{self.name} ({self.status()}, ${self.monthly_cost():.2f}/month)"


web = Server("web-1", 93.5, 0.096)
dev = Server("dev-1", 12.0, 0.0208)

print(web.status())                 # CRITICAL
print(f"${web.monthly_cost():.2f}") # $70.08
print(web)                          # uses __str__
print(dev)

dev.stop()                          # Python passes dev as self automatically
print(dev)                          # dev-1 (STOPPED, $0.00/month)

# web.status() is just a short way of writing:
print(Server.status(web))           # the same call - this is where "self" comes from
