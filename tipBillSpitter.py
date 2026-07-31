""" Build a reusable toolkit of functions for splitting a restaurant bill. 
You'll write small, focused functions — one to calculate a tip, one to split the total among diners — then call them on a few sample bills. 
Packaging logic into functions you can reuse is one of the biggest leaps in becoming a real programmer, and this project makes that click.

You'll use everything through Section 6: variables, math, conditionals, loops, dictionaries, and functions (defining, parameters,
 return values, and default arguments).

Write at least two functions: one for the tip, one for splitting the bill
Use parameters and return values (don't just print inside the function)
Give at least one function a default argument (e.g. default party size or default tip percent)
Call your functions on a couple of example bills and print the results
    

calculate_tip(amount, percent=0.18) → returns the tip amount
split_bill(total, people=2) → returns the per-person share
Compute a bill's tip, add it to the total, then split it
Call the functions on at least two different bills and print clear results
menu with price print on seprate lines

Bill: $80.00 | Tip (18%): $14.40 | Total: $94.40
Split 4 ways: $23.60 each

Bill: $52.50 | Tip (20%): $10.50 | Total: $63.00
Split 3 ways: $21.00 each
 """
menu={"steak": 25.00, "salad": 10.00, "pasta": 15.00, "dessert": 8.00, "drink": 3.00}

order1 = ["steak", "salad", "drink"]
order2 = ["pasta", "dessert", "drink", "drink"]
order3 = ["steak", "pasta", "dessert", "drink", "drink"]
order4 = ["salad", "pasta", "dessert", "drink"]

def calculate_order_total(order):
    """Calculate the total cost of an order based on the menu prices."""
    total = 0
    for item in order:
        total += menu.get(item, 0)  # Get the price from the menu, default to 0 if item not found
    return total


def calculate_tip(amount, percent=0.18):
    """Calculate the tip amount based on the bill amount and tip percentage."""
    tip_amount = amount * percent
    return tip_amount

def split_bill(total, people=2):
    """Split the total amount among a given number of people."""
    per_person = total / people
    return per_person

# Example 1
bill1 = calculate_order_total(order1)
tip1 = calculate_tip(bill1, 0.18)
total1 = bill1 + tip1
split1 = split_bill(total1, 4)
print("_" * 40)
print("Order1: ") 
for item in order1:
    print(f"  - {item}: ${menu.get(item, 0):.2f}")
print("_" * 40)
print(f"Bill: ${bill1:.2f} | Tip (18%): ${tip1:.2f} | Total: ${total1:.2f}")
print(f"Split 4 ways: ${split1:.2f} each\n")

# Example 2
bill2 = calculate_order_total(order2)
tip2 = calculate_tip(bill2, 0.20)
total2 = bill2 + tip2
split2 = split_bill(total2, 3)
print("_" * 40)
print("Order2: ") 
for item in order2:
    print(f"  - {item}: ${menu.get(item, 0):.2f}")
print("_" * 40)
print(f"Bill: ${bill2:.2f} | Tip (20%): ${tip2:.2f} | Total: ${total2:.2f}")
print(f"Split 3 ways: ${split2:.2f} each") 

#Example 3
bill3 = calculate_order_total(order3)
tip3 = calculate_tip(bill3)  # Using default tip percentage of 18%
total3 = bill3 + tip3
split3 = split_bill(total3, 5)  # Splitting among 5 people
print("_" * 40)
print("Order3: ") 
for item in order3:
    print(f"  - {item}: ${menu.get(item, 0):.2f}")
print("_" * 40)
print(f"Bill: ${bill3:.2f} | Tip (18%): ${tip3:.2f} | Total: ${total3:.2f}")
print(f"Split 5 ways: ${split3:.2f} each")

#Example 4
bill4 = calculate_order_total(order4)
tip4 = calculate_tip(bill4, 0.25)  # Using a custom tip percentage of 25%
total4 = bill4 + tip4
split4 = split_bill(total4, 6)  # Splitting among 6 people
print("_" * 40)
print("Order4: ") 
for item in order4:
    print(f"  - {item}: ${menu.get(item, 0):.2f}")
print("_" * 40)
print(f"Bill: ${bill4:.2f} | Tip (25%): ${tip4:.2f} | Total: ${total4:.2f}")
print(f"Split 6 ways: ${split4:.2f} each")