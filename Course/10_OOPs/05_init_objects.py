# A constructor is a special method that is automatically called when an object of a class is created.
# It is used to initialize the attributes of the class.
# In Python, the constructor method is defined using the `__init__` method.
# In easy words, the constructor is like a setup function that prepares the object for use.
class ChaiOrder:
    def __init__(self, type_, size):
        self.type = type_  # Initialize the type of chai (e.g., masala, ginger, etc.)
        self.size = size    # Initialize the size of the chai cup in ml

    def summary(self):
        return f"This is a {self.size} ml cup of {self.type} chai."


order1 = ChaiOrder("masala", 150)
print(order1.summary())  # Output: This is a 150 ml cup of masala chai.

order2 = ChaiOrder("ginger", 200)
print(order2.summary())  # Output: This is a 200 ml cup of ginger chai.



# So, in this example, the `__init__` method is the constructor that initializes the `type` and `size` attributes of the
# `ChaiOrder` class when a new object is created.

# So here is the summary of the constructor using this code example:
# 1. The `__init__` method is defined within the class and takes parameters that are used to initialize the object's attributes.
# 2. When a new object of the class is created, the `__init__` method is automatically called, and the provided arguments are passed to it.
# 3. Here, the `type_` and `size` parameters are used to set the `type` and `size` attributes of the `ChaiOrder` object.
# 4. The `summary` method is a regular method that can be called on the object to get a description of the order.
# 5. The constructor allows for the creation of multiple objects with different attributes, as seen with `order1` and `order2`.


# Note: We use `type_` instead of `type` as a parameter name to avoid conflict with the built-in `type()` function in Python.
