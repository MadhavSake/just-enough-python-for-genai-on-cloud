# Lesson 06 - Exercise 3 solution: Clean and total cost values
# Run: python lesson-06-loops\solutions\ex3_clean_costs.py

costs_text = ["120.5", "80", "N/A", "45.25", "", "300"]

valid_costs = []
skipped = 0

for value in costs_text:
    # a valid number has only digits once we remove ONE decimal point
    if not value.replace(".", "", 1).isdigit():
        print(f"Skipping invalid value: '{value}'")
        skipped += 1
        continue
    valid_costs.append(float(value))

print(f"Valid costs : {valid_costs}")
print(f"Total       : ${sum(valid_costs):,.2f}")
print(f"Skipped     : {skipped}")
