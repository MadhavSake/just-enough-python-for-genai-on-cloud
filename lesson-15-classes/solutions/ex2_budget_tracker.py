# Lesson 15 - Exercise 2 solution: A budget tracker
# Run: python lesson-15-classes\solutions\ex2_budget_tracker.py

class Budget:
    def __init__(self, limit: float):
        self.limit = limit
        self.costs: dict[str, float] = {}

    def add_cost(self, name: str, amount: float) -> None:
        if amount < 0:
            raise ValueError("amount cannot be negative")
        self.costs[name] = self.costs.get(name, 0) + amount

    def spent(self) -> float:
        return sum(self.costs.values())

    def remaining(self) -> float:
        return self.limit - self.spent()

    def status(self) -> str:
        used = self.spent() / self.limit
        if used > 1:
            return f"EXCEEDED ({used:.0%})"
        return f"WARNING ({used:.0%})" if used >= 0.8 else f"OK ({used:.0%})"


budget = Budget(500)
budget.add_cost("ec2", 280)
budget.add_cost("s3", 45.5)
print(f"Spent ${budget.spent():.2f}, remaining ${budget.remaining():.2f} -> {budget.status()}")
budget.add_cost("ec2", 120)
print(f"Spent ${budget.spent():.2f}, remaining ${budget.remaining():.2f} -> {budget.status()}")
print("By service:", budget.costs)
