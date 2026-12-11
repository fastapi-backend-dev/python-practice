def add_vat(price, vat_rate=0.1):
    """
    Calculate the price including VAT.

    Parameters:
    price (float): The original price of the item.
    vat_rate (float): The VAT rate to apply. Default is 0.1 (10%).

    Returns:
    float: The price including VAT.
    """
    return price * (1 + vat_rate)


# order1 = add_vat(100)
# order2 = add_vat(200, 0.2)
# order3 = add_vat(150, 0.15)

# print(f"Total price for order 1 (with VAT): {order1:.2f}")
# print(f"Total price for order 2 (with VAT): {order2:.2f}")
# print(f"Total price for order 3 (with VAT): {order3:.2f}")

prices = [100, 200, 150]
for price in prices:
    total_price = add_vat(price)
    print(f"Original price: {price}, Total price with VAT: {total_price:.2f}")
