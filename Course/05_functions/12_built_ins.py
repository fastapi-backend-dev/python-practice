# def chai_flavor(flavor="Masala"):
#     """
#     Returns the flavor of chai. If no flavor is provided, it defaults to "Masala".
#     """
#     return flavor


# print(chai_flavor.__doc__)  # Output: Returns the flavor of chai. If no flavor is provided, it defaults to "Masala".
# print(chai_flavor.__name__)  # Output: chai_flavor

# help(len)


def generate_bill(chai=0, samosa=0):
    """
    Calculate the total bill for chai and samosas.

    :param chai: Number of chai cups ordered (default is 0, Rs. 20 each)
    :param samosa: Number of samosas ordered (default is 0, Rs. 30 each)
    :return: Total bill amount, and a thank you message.
    """
    total = (chai * 20) + (samosa * 30)
    return total, "Thank you for your order!"
