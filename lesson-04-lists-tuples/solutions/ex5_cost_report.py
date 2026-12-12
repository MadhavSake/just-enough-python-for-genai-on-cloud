# Lesson 04 - Exercise 5 solution: Cloud cost report
# Run: python lesson-04-lists-tuples\solutions\ex5_cost_report.py

MONTHS = ("Jan", "Feb", "Mar", "Apr", "May", "Jun")   # tuple: fixed values
costs = [250.0, 310.5, 290.0, 405.75, 380.0, 460.25]

total = sum(costs)
average = total / len(costs)
cheapest_month = MONTHS[costs.index(min(costs))]
priciest_month = MONTHS[costs.index(max(costs))]
top_3 = sorted(costs, reverse=True)[:3]
growth = (costs[-1] - costs[0]) / costs[0]

print(f"Total     : ${total:,.2f}")
print(f"Average   : ${average:,.2f}")
print(f"Cheapest  : {cheapest_month} (${min(costs):,.2f})")
print(f"Priciest  : {priciest_month} (${max(costs):,.2f})")
print(f"Top 3     : {top_3}")
print(f"Growth    : {growth:.1%} from {MONTHS[0]} to {MONTHS[-1]}")
