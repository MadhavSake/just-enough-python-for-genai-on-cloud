# Lesson 09 - Exercise 4 solution: Region-based pricing
# Run: python lesson-09-project-cost-estimator\solutions\ex4_region_pricing.py
#
# Each region has a price multiplier (example values). Add a "region" key to every cart item.

CATALOG = {"t3.small": {"price_per_hour": 0.0208}, "m5.large": {"price_per_hour": 0.096}}
HOURS = {"prod": 730, "dev": 220}
REGION_MULTIPLIER = {"us-east-1": 1.00, "ap-south-1": 1.06, "eu-west-1": 1.10}

def item_monthly_cost(item: dict) -> float:
    base = CATALOG[item["type"]]["price_per_hour"] * item["count"] * HOURS[item["env"]]
    return base * REGION_MULTIPLIER[item["region"]]

item = {"type": "m5.large", "count": 2, "env": "prod"}
for region in REGION_MULTIPLIER:
    cost = item_monthly_cost(item | {"region": region})
    print(f"{region:<11} ${cost:>8.2f}/month")

cheapest = min(REGION_MULTIPLIER, key=lambda r: item_monthly_cost(item | {"region": r}))
print(f"Cheapest region: {cheapest}")
