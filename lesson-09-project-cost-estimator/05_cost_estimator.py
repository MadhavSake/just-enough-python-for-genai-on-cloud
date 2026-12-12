# Lesson 09 - Part 5: Project #1 - Cloud Cost Estimator CLI (the full program)
# Run: python lesson-09-project-cost-estimator\05_cost_estimator.py
#
# Features:
#   - Pick servers from a catalog, set how many and for which environment
#   - Add storage
#   - View, remove, and see a full cost report with a budget check
#
# NOTE: prices are EXAMPLES for learning, not real-time cloud prices.

# ---------------- Settings (constants) ----------------
CATALOG = {
    "t3.micro":  {"vcpu": 2, "memory_gb": 1, "price_per_hour": 0.0104},
    "t3.small":  {"vcpu": 2, "memory_gb": 2, "price_per_hour": 0.0208},
    "t3.medium": {"vcpu": 2, "memory_gb": 4, "price_per_hour": 0.0416},
    "m5.large":  {"vcpu": 2, "memory_gb": 8, "price_per_hour": 0.096},
    "c5.xlarge": {"vcpu": 4, "memory_gb": 8, "price_per_hour": 0.17},
}
HOURS = {"prod": 730, "dev": 220}
STORAGE_PRICE_PER_GB = 0.08
MENU = ["Add servers", "Set storage", "View cart", "Remove an item", "Cost report", "Exit"]

# ---------------- Input helpers ----------------
def ask_int(prompt: str, minimum: int = 1, maximum: int = 1000) -> int:
    while True:
        text = input(prompt).strip()
        if text.isdigit() and minimum <= int(text) <= maximum:
            return int(text)
        print(f"  Please type a whole number from {minimum} to {maximum}.")

def ask_choice(prompt: str, options: list[str]) -> str:
    while True:
        for i, option in enumerate(options, start=1):
            print(f"  {i}. {option}")
        text = input(prompt).strip().lower()
        if text.isdigit() and 1 <= int(text) <= len(options):
            return options[int(text) - 1]
        if text in options:
            return text
        print("  Invalid choice, try again.")

# ---------------- Calculations (pure functions) ----------------
def item_monthly_cost(item: dict) -> float:
    price = CATALOG[item["type"]]["price_per_hour"]
    return price * item["count"] * HOURS[item["env"]]

def storage_monthly_cost(gb: int) -> float:
    return gb * STORAGE_PRICE_PER_GB

def total_monthly_cost(cart: list[dict], storage_gb: int) -> float:
    return sum(item_monthly_cost(i) for i in cart) + storage_monthly_cost(storage_gb)

# ---------------- Screens ----------------
def show_cart(cart: list[dict]) -> None:
    if not cart:
        print("  The cart is empty.")
        return
    for i, item in enumerate(cart, start=1):
        label = f"{item['count']} x {item['type']} ({item['env']})"
        print(f"  {i}. {label:<24} ${item_monthly_cost(item):>8.2f}/month")

def add_servers(cart: list[dict]) -> None:
    server_type = ask_choice("Server type: ", list(CATALOG))
    count = ask_int("How many? ", minimum=1, maximum=100)
    env = ask_choice("Environment: ", list(HOURS))
    cart.append({"type": server_type, "count": count, "env": env})
    print(f"  Added {count} x {server_type} ({env}).")

def remove_item(cart: list[dict]) -> None:
    if not cart:
        print("  Nothing to remove.")
        return
    show_cart(cart)
    position = ask_int("Item number to remove: ", minimum=1, maximum=len(cart))
    removed = cart.pop(position - 1)
    print(f"  Removed {removed['count']} x {removed['type']}.")

def show_report(cart: list[dict], storage_gb: int, budget: float) -> None:
    if not cart and storage_gb == 0:
        print("  Nothing to report yet.")
        return
    print("\n" + "=" * 46)
    print("           MONTHLY CLOUD COST REPORT")
    print("=" * 46)
    show_cart(cart)
    if storage_gb:
        label = f"Storage: {storage_gb} GB"
        print(f"     {label:<24} ${storage_monthly_cost(storage_gb):>8.2f}/month")
    total = total_monthly_cost(cart, storage_gb)
    print("-" * 46)
    print(f"  Monthly total : ${total:>10,.2f}")
    print(f"  Yearly total  : ${total * 12:>10,.2f}")
    if cart:
        biggest = max(cart, key=item_monthly_cost)
        share = item_monthly_cost(biggest) / total
        print(f"  Biggest item  : {biggest['type']} ({share:.0%} of the bill)")
    used = total / budget
    if used > 1:
        print(f"  BUDGET EXCEEDED: {used:.0%} of ${budget:,.0f}")
    elif used >= 0.8:
        print(f"  Budget warning: {used:.0%} of ${budget:,.0f}")
    else:
        print(f"  Within budget: {used:.0%} of ${budget:,.0f}")
    print("=" * 46 + "\n")

# ---------------- Main program ----------------
def main() -> None:
    print("Cloud Cost Estimator  (example prices, for learning only)\n")
    budget = ask_int("Your monthly budget in dollars: ", minimum=1, maximum=1_000_000)
    cart = []
    storage_gb = 0
    while True:
        print("\nMenu:")
        choice = ask_choice("Choose: ", [m.lower() for m in MENU])
        if choice == "add servers":
            add_servers(cart)
        elif choice == "set storage":
            storage_gb = ask_int("Storage in GB: ", minimum=0, maximum=100_000)
        elif choice == "view cart":
            show_cart(cart)
        elif choice == "remove an item":
            remove_item(cart)
        elif choice == "cost report":
            show_report(cart, storage_gb, budget)
        else:
            print("Goodbye!")
            break

# Run main() only when this file is run directly (not when it's imported)
if __name__ == "__main__":
    main()
