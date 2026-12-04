# Reflection Question 1:
# The most surprising thing about Python lists is how flexible negative indexing and step slicing are,
# allowing you to grab items from the end or skip elements without writing counter logic. I also found
# it interesting that mutating a list in place changes the original variable directly, whereas tuples
# lock values in place to prevent accidental edits.
#
# Reflection Question 2:
# In a retail or operations role, keeping track of daily store sales or restock items in a Python list
# would save significant time compared to manually scrolling, filtering, and typing formulas in Excel.
# Once you have a list of values, you can immediately compute totals, averages, and filtered subsets
# in a repeatable script without risking accidental cell shifts.


# EXERCISE 1 
inventory = ["pen", "notebook", "stapler", "tape", "marker"]
print(inventory)
print(len(inventory))


# EXERCISE 2 
first_item = inventory[0]
last_item = inventory[-1]
middle_index = len(inventory) // 2
middle_item = inventory[middle_index]

print(first_item)
print(last_item)
print(middle_item)


# EXERCISE 3 
first_three = inventory[:3]
last_two = inventory[-2:]
every_other = inventory[::2]

print(first_three)
print(last_two)
print(every_other)



# EXERCISE 4 
inventory.append("envelope")
print("After append:", inventory)

inventory.remove("tape")
print("After remove:", inventory)

inventory.sort()
print("After sort:", inventory)



# EXERCISE 5 
coords = (40.7128, -74.0060)

try:
    coords[0] = 99
except TypeError as e:
    print("Caught TypeError:", e)
    print(
        "Tuples are useful for coordinates because immutability protects latitude and longitude "
        "pairs from being accidentally overwritten during calculations or data passing."
    )

print(coords)



# EXERCISE 6

sales = [100, 250, 75, 480, 200]
total_sales = sum(sales)
sales_count = len(sales)
average_sales = total_sales / sales_count
best_day = max(sales)
worst_day = min(sales)

print("Total:", total_sales)
print("Count:", sales_count)
print("Average:", average_sales)
print("Best:", best_day)
print("Worst:", worst_day)



# EXERCISE 7
prices = [9.99, 14.99, 4.99, 24.99, 1.99]
discounted = []

for price in prices:
    discounted_price = round(price * 0.90, 2)
    discounted.append(discounted_price)

print("Original prices:", prices)
print("Discounted prices:", discounted)



# EXERCISE 8 
sales_data = [340, 127, 589, 204, 467, 88, 731, 315, 62, 490]
high_sales = []

for amount in sales_data:
    if amount > 300:
        high_sales.append(amount)

high_sales_count = len(high_sales)
high_sales_avg = sum(high_sales) / high_sales_count

print("High sales:", high_sales)
print("Count:", high_sales_count)
print(f"Average: {high_sales_avg:.2f}")