# Lesson 09 - Exercise 5 solution: Build an AI prompt asking for cost-saving advice
# Run: python lesson-09-project-cost-estimator\solutions\ex5_ai_advice_prompt.py
#
# We don't call a real AI yet (that's Lesson 22). We build the exact messages we would send.

CATALOG = {"t3.small": {"price_per_hour": 0.0208}, "m5.large": {"price_per_hour": 0.096},
           "c5.xlarge": {"price_per_hour": 0.17}}
HOURS = {"prod": 730, "dev": 220}

def item_monthly_cost(item: dict) -> float:
    return CATALOG[item["type"]]["price_per_hour"] * item["count"] * HOURS[item["env"]]

def cart_summary(cart: list[dict], budget: float) -> str:
    lines = [f"- {i['count']} x {i['type']} ({i['env']}): ${item_monthly_cost(i):.2f}/month" for i in cart]
    total = sum(item_monthly_cost(i) for i in cart)
    lines.append(f"Total: ${total:.2f}/month, budget: ${budget:.2f}/month")
    return "\n".join(lines)

def build_advice_messages(cart: list[dict], budget: float) -> list[dict]:
    system = ("You are a cloud cost expert. Give exactly 3 short, specific tips to reduce cost. "
              "Mention the server type in each tip.")
    user = "Here is my planned cloud setup:\n" + cart_summary(cart, budget) + "\nHow can I save money?"
    return [{"role": "system", "content": system}, {"role": "user", "content": user}]

cart = [{"type": "c5.xlarge", "count": 3, "env": "prod"},
        {"type": "m5.large", "count": 4, "env": "dev"},
        {"type": "t3.small", "count": 2, "env": "prod"}]
for m in build_advice_messages(cart, budget=400):
    print(f"[{m['role']}]\n{m['content']}\n")
