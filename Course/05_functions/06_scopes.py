# def chai_order():
#     chai_type = "Masala Chai"    # Local variable
#     print("Chai type inside function:", chai_type)


# chai_type = "Green Tea"  # Global variable
# chai_order()  # Calling the function
# print("Chai type outside function:", chai_type)


def chai_order():
    chai_order_type = "Masala Chai"  # Enclosing variable
    def inner_function():
        chai_order_type = "Green Tea"  # Local variable
        print("Chai type inside inner function:", chai_order_type)
    print("Chai type inside outer function:", chai_order_type)
    inner_function()


chai_order_type = "Black Tea"  # Global variable
chai_order()  # Calling the function
print("Chai type outside function:", chai_order_type)
