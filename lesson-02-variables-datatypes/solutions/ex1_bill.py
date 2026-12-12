# Lesson 02 - Exercise 1 solution: Shopping bill
# Run: python lesson-02-variables-datatypes\solutions\ex1_bill.py
#
# Try the exercise yourself first! Look at this only after you have tried.

item_name = "Pen"          # str   - name of the item
quantity = 5               # int   - how many items
price_per_item = 12.5      # float - price of one item

# Bonus: calculate the total in code instead of typing 62.50
total_price = quantity * price_per_item

print(f"You bought {quantity} {item_name}. Total price: {total_price:.2f}")
