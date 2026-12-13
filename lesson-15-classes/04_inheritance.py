# Lesson 15 - Part 4: Inheritance - a new class built on an existing one
# Run: python lesson-15-classes\04_inheritance.py

class CloudResource:
    """Things every cloud resource has."""

    def __init__(self, name: str, region: str):
        self.name = name
        self.region = region

    def monthly_cost(self) -> float:
        return 0.0

    def describe(self) -> str:
        return f"{type(self).__name__} {self.name} in {self.region}: ${self.monthly_cost():.2f}/month"


class VirtualMachine(CloudResource):         # VirtualMachine IS A CloudResource
    def __init__(self, name: str, region: str, price_per_hour: float):
        super().__init__(name, region)        # let the parent set name and region
        self.price_per_hour = price_per_hour

    def monthly_cost(self) -> float:          # override: replace the parent's version
        return self.price_per_hour * 730


class StorageBucket(CloudResource):
    def __init__(self, name: str, region: str, size_gb: float):
        super().__init__(name, region)
        self.size_gb = size_gb

    def monthly_cost(self) -> float:
        return self.size_gb * 0.023


resources = [
    VirtualMachine("web-1", "ap-south-1", 0.096),
    StorageBucket("logs", "ap-south-1", 500),
    VirtualMachine("db-1", "us-east-1", 0.192),
]

# One loop, different classes: each one uses its OWN monthly_cost() ("polymorphism")
for r in resources:
    print(r.describe())                       # describe() is inherited from CloudResource
print(f"Total: ${sum(r.monthly_cost() for r in resources):.2f}")

print(isinstance(resources[0], CloudResource))   # True - a VM is also a CloudResource


# You already used inheritance in Lesson 12:
class ConfigError(Exception):                 # ConfigError IS AN Exception
    """Raised when a config is invalid."""

print(issubclass(ConfigError, Exception))     # True - that's why "except Exception" catches it
