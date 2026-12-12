# Lesson 02 - Exercise 3 solution: Cloud server cost
# Run: python lesson-02-variables-datatypes\solutions\ex3_server_cost.py

HOURS_PER_MONTH = 730          # constant: average hours in a month

cost_per_hour = 0.0416         # price of one server per hour (dollars)
server_count = 3

monthly_cost = cost_per_hour * server_count * HOURS_PER_MONTH
yearly_cost = monthly_cost * 12

print(f"Monthly cost for {server_count} servers: ${monthly_cost:,.2f}")   # $91.10
print(f"Yearly cost: ${yearly_cost:,.2f}")                                # $1,093.25
