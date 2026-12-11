# chai_order = "Ginger Chai"


# def order_chai(chai_order):
#     print(f"Your order is: {chai_order}")


# order_chai(chai_order)

chai = [1, 2, 3]


# def edit_chai(cups):
#     cups[1] = 5  # Modify the second element of the list


# edit_chai(chai)  # Call the function to modify the list
# print("Chai cups after editing:", chai)  # Output: [1, 5, 3]


# Since lists are mutable, if you use a list as a default argument, it can lead to unexpected behavior. Here's an example:
# We were expecting the function to create a new list each time it's called, but instead, it modifies the same list.
# def order_chai(orders=[]):
#     orders.append("Ginger Chai")
#     print(f"Your order is: {orders}")


# order_chai()  # First call, should print: Your order is: ['Ginger Chai']
# order_chai()  # Second call, should print: Your order is: ['Ginger Chai', 'Ginger Chai']


# Here is a better way to handle default arguments by using None as the default value and creating a new list inside the function if needed:
# By using None as the default value, we ensure that a new list is created each time the function is called without an argument.
def order_chai(orders=None):
    if orders is None:
        orders = []


order_chai()  # First call, should print: Your order is: []
order_chai()  # Second call, should print: Your order is: []