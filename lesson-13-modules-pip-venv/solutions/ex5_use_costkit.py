# Lesson 13 - Exercise 5 solution: Build and use your own package
# Run: python lesson-13-modules-pip-venv\solutions\ex5_use_costkit.py

import os

import costkit

prices = costkit.load_prices()
print("Server types:", sorted(prices))

for server_type, count in [("t3.medium", 3), ("m5.large", 2)]:
    print(f"{count} x {server_type:<9} ${costkit.monthly_cost(prices, server_type, count):>7.2f}/month")

try:
    costkit.monthly_cost(prices, "x9.huge")
except KeyError as error:
    print("Error:", error.args[0])

os.environ["HOURS_PER_MONTH"] = "220"              # e.g. dev servers: working hours only
print(f"Dev hours only: 3 x t3.medium ${costkit.monthly_cost(prices, 't3.medium', 3):.2f}/month")
