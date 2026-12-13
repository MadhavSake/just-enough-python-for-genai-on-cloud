# Lesson 15 - Exercise 1 solution: A Server class
# Run: python lesson-15-classes\solutions\ex1_server_class.py

class Server:
    def __init__(self, name: str, cpu: float):
        self.name = name
        self.cpu = cpu

    def is_busy(self) -> bool:
        return self.cpu > 80

    def __str__(self) -> str:
        label = "BUSY" if self.is_busy() else "ok"
        return f"{self.name}: {self.cpu}% ({label})"


servers = [Server("web-1", 45.0), Server("web-2", 91.5), Server("db-1", 80.0)]
for s in servers:
    print(s)
print("Busy:", [s.name for s in servers if s.is_busy()])
