# Lesson 04 - Exercise 1 solution: Shopping list
# Run: python lesson-04-lists-tuples\solutions\ex1_shopping_list.py

shopping = ["milk", "bread", "eggs"]

shopping.append("butter")       # add at the end
shopping.insert(0, "coffee")    # add at the start
shopping.remove("bread")        # remove by value

print(f"Items ({len(shopping)}): {shopping}")
print(f"Sorted: {', '.join(sorted(shopping))}")
print(f"First: {shopping[0]} | Last: {shopping[-1]}")
