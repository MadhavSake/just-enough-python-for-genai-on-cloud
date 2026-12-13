# Lesson 15 - Exercise 4 solution: Inheritance with cloud resources
# Run: python lesson-15-classes\solutions\ex4_resources.py

class CloudResource:
    def __init__(self, name: str):
        self.name = name

    def monthly_cost(self) -> float:
        return 0.0

    def __str__(self) -> str:
        return f"{type(self).__name__:<15} {self.name:<10} ${self.monthly_cost():>8.2f}"


class VirtualMachine(CloudResource):
    def __init__(self, name: str, price_per_hour: float, count: int = 1):
        super().__init__(name)
        self.price_per_hour = price_per_hour
        self.count = count

    def monthly_cost(self) -> float:
        return self.price_per_hour * self.count * 730


class StorageBucket(CloudResource):
    def __init__(self, name: str, size_gb: float):
        super().__init__(name)
        self.size_gb = size_gb

    def monthly_cost(self) -> float:
        return self.size_gb * 0.023


class LoadBalancer(CloudResource):
    def monthly_cost(self) -> float:        # no __init__: it uses the parent's
        return 0.0225 * 730


resources = [VirtualMachine("web", 0.096, count=3), StorageBucket("logs", 1200),
             LoadBalancer("public-lb"), VirtualMachine("db", 0.192)]
for r in resources:
    print(r)
print(f"{'TOTAL':<26} ${sum(r.monthly_cost() for r in resources):>8.2f}")
