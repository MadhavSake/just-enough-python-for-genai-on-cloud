# Lesson 09 - Exercise 2 solution: Show daily, monthly and yearly cost per item
# Run: python lesson-09-project-cost-estimator\solutions\ex2_yearly_and_daily.py

CATALOG = {"t3.small": {"price_per_hour": 0.0208}, "m5.large": {"price_per_hour": 0.096}}
HOURS = {"prod": 730, "dev": 220}

def item_monthly_cost(item: dict) -> float:
    return CATALOG[item["type"]]["price_per_hour"] * item["count"] * HOURS[item["env"]]

def show_cart(cart: list[dict]) -> None:
    print(f"{'Item':<22}{'Daily':>9}{'Monthly':>11}{'Yearly':>12}")
    for item in cart:
        monthly = item_monthly_cost(item)
        label = f"{item['count']} x {item['type']} ({item['env']})"
        print(f"{label:<22}{monthly / 30:>9.2f}{monthly:>11.2f}{monthly * 12:>12,.2f}")

cart = [{"type": "m5.large", "count": 2, "env": "prod"},
        {"type": "t3.small", "count": 3, "env": "dev"}]
show_cart(cart)
