# Lesson 15 - Exercise 3 solution: An inventory of Server objects
# Run: python lesson-15-classes\solutions\ex3_inventory.py

class Server:
    def __init__(self, name: str, cpu: float, price_per_hour: float):
        self.name = name
        self.cpu = cpu
        self.price_per_hour = price_per_hour

    def monthly_cost(self) -> float:
        return self.price_per_hour * 730


class Inventory:
    def __init__(self):
        self.servers: list[Server] = []

    def add(self, server: Server) -> None:
        if any(s.name == server.name for s in self.servers):
            raise ValueError(f"{server.name} already exists")
        self.servers.append(server)

    def remove(self, name: str) -> None:
        self.servers = [s for s in self.servers if s.name != name]

    def busiest(self) -> Server:
        return max(self.servers, key=lambda s: s.cpu)

    def total_cost(self) -> float:
        return sum(s.monthly_cost() for s in self.servers)

    def __len__(self) -> int:
        return len(self.servers)


inv = Inventory()
inv.add(Server("web-1", 45.0, 0.096))
inv.add(Server("web-2", 93.5, 0.096))
inv.add(Server("db-1", 78.0, 0.192))
print(f"{len(inv)} servers, ${inv.total_cost():.2f}/month, busiest: {inv.busiest().name}")
inv.remove("web-2")
print(f"{len(inv)} servers, ${inv.total_cost():.2f}/month, busiest: {inv.busiest().name}")
try:
    inv.add(Server("db-1", 10.0, 0.1))
except ValueError as error:
    print("Error:", error)
