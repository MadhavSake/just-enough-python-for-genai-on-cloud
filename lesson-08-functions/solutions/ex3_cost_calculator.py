# Lesson 08 - Exercise 3 solution: Cloud cost calculator
# Run: python lesson-08-functions\solutions\ex3_cost_calculator.py

HOURS_PER_MONTH = 730

def server_cost(cost_per_hour: float, count: int = 1) -> tuple[float, float]:
    """Return (monthly, yearly) cost."""
    monthly = cost_per_hour * count * HOURS_PER_MONTH
    return monthly, monthly * 12

def apply_discount(amount: float, percent: float = 0) -> float:
    return amount * (1 - percent / 100)

monthly, yearly = server_cost(0.0416, count=3)
print(f"Monthly : ${monthly:,.2f}")
print(f"Yearly  : ${yearly:,.2f}")
print(f"Yearly with 20% discount: ${apply_discount(yearly, 20):,.2f}")
print(f"Single server monthly   : ${server_cost(0.0416)[0]:,.2f}")
