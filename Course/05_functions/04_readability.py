def calculate_bills(cups, price_per_cup):
    total_bill = cups * price_per_cup
    return total_bill


order1 = calculate_bills(3, 15)
order2 = calculate_bills(5, 20)
order3 = calculate_bills(8, 8)

print(f"Total bill for order 1: {order1}")
print(f"Total bill for order 2: {order2}")
print(f"Total bill for order 3: {order3}")
