# Lesson 09 - Exercise 3 solution: Bulk discount
# Run: python lesson-09-project-cost-estimator\solutions\ex3_bulk_discount.py
#
# Rule: 10 or more servers in total -> 10% off servers; 20 or more -> 15% off.

CATALOG = {"t3.small": {"price_per_hour": 0.0208}, "m5.large": {"price_per_hour": 0.096}}
HOURS = {"prod": 730, "dev": 220}

def item_monthly_cost(item: dict) -> float:
    return CATALOG[item["type"]]["price_per_hour"] * item["count"] * HOURS[item["env"]]

def discount_rate(total_servers: int) -> float:
    if total_servers >= 20:
        return 0.15
    if total_servers >= 10:
        return 0.10
    return 0.0

def servers_cost_after_discount(cart: list[dict]) -> tuple[float, float]:
    """Return (cost after discount, discount rate)."""
    total_servers = sum(item["count"] for item in cart)
    rate = discount_rate(total_servers)
    cost = sum(item_monthly_cost(item) for item in cart)
    return cost * (1 - rate), rate

cart = [{"type": "m5.large", "count": 4, "env": "prod"},
        {"type": "t3.small", "count": 8, "env": "dev"}]
before = sum(item_monthly_cost(i) for i in cart)
after, rate = servers_cost_after_discount(cart)
print(f"Servers in cart : {sum(i['count'] for i in cart)}")
print(f"Before discount : ${before:,.2f}")
print(f"Discount        : {rate:.0%}")
print(f"After discount  : ${after:,.2f}")
