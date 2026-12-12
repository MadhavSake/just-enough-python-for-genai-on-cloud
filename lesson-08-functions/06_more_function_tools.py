# Lesson 08 - Part 6: Type hints, functions as values, lambda
# Run: python lesson-08-functions\06_more_function_tools.py

# --- Type hints: say what types go in and come out ---
# They don't change how the code runs, but they help you, your team and your editor.
def monthly_cost(cost_per_hour: float, count: int = 1) -> float:
    return cost_per_hour * count * 730

print(monthly_cost(0.05, 2))

def find_server(name: str, servers: list[str]) -> bool:
    return name in servers

print(find_server("db-1", ["web-1", "db-1"]))

# --- Functions are values: you can store them and pass them to other functions ---
def to_upper(text: str) -> str:
    return text.upper()

def apply_to_all(items: list[str], func) -> list[str]:
    return [func(item) for item in items]

print(apply_to_all(["web-1", "db-1"], to_upper))     # ['WEB-1', 'DB-1']

# You already used this idea: key= in sorted() and max() takes a function
servers = ["web-10", "db-1", "cache-100"]
print(sorted(servers, key=len))                       # shortest name first

# --- lambda: a tiny function without a name, written in one line ---
#   lambda inputs: result
double = lambda x: x * 2
print(double(21))                                     # 42

costs = [("ec2", 310.5), ("s3", 45.2), ("rds", 198.0)]
print(sorted(costs, key=lambda item: item[1], reverse=True))  # sort by the cost
