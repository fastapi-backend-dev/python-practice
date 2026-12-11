# Just be cautious when using global variables, as they can lead to unexpected behavior if not managed carefully.
# They can make code harder to understand and maintain, especially in larger programs. It's often better to pass variables as parameters or
# return values from functions instead of relying on global state.
chai_type = "Masala Chai"  # Global variable


def take_order():
    def kitchen():
        global chai_type  # Declare that we are using the global variable
        chai_type = "Green Tea"  # Modify the global variable
    kitchen()  # Call the inner function to modify the global variable


take_order()  # Call the outer function
print("Chai type outside function:", chai_type)  # Output: Green Tea
