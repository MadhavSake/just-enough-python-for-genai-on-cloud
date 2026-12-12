# Lesson 09 - Part 4 (Step 3): Calculation functions (no input, easy to test)
# Run: python lesson-09-project-cost-estimator\04_step3_calculations.py

HOURS = {"prod": 730, "dev": 220}       # dev servers run only in working hours
STORAGE_PRICE_PER_GB = 0.08             # example price per GB per month

CATALOG = {
    "t3.small": {"price_per_hour": 0.0208},
    "m5.large": {"price_per_hour": 0.096},
}

def item_monthly_cost(catalog: dict, item: dict) -> float:
    """Monthly cost of one cart item: price x count x hours for its environment."""
    price = catalog[item["type"]]["price_per_hour"]
    return price * item["count"] * HOURS[item["env"]]

def storage_monthly_cost(gb: int) -> float:
    return gb * STORAGE_PRICE_PER_GB

def total_monthly_cost(catalog: dict, cart: list[dict], storage_gb: int = 0) -> float:
    servers = sum(item_monthly_cost(catalog, item) for item in cart)
    return servers + storage_monthly_cost(storage_gb)

# Test with a sample cart - no typing needed, so we can check the maths
cart = [
    {"type": "m5.large", "count": 2, "env": "prod"},
    {"type": "t3.small", "count": 3, "env": "dev"},
]
for item in cart:
    print(f"{item['count']} x {item['type']} ({item['env']}): ${item_monthly_cost(CATALOG, item):.2f}")
print(f"Storage 100 GB: ${storage_monthly_cost(100):.2f}")
print(f"Total: ${total_monthly_cost(CATALOG, cart, storage_gb=100):.2f}")

# Quick self-checks: if a formula is wrong, the program stops and tells you
assert round(item_monthly_cost(CATALOG, cart[0]), 2) == 140.16   # 0.096 * 2 * 730
assert round(storage_monthly_cost(100), 2) == 8.00
print("All checks passed")
