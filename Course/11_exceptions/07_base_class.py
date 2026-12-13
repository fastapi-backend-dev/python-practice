# Three ways to access base class init method from derived class in Python:
# 1. Code Duplication: Directly call the base class's `__init__` method using the base class name.
# 2. Using Base Class Name: Call the base class's `__init__` method using the base class name and `self`.
# 3. Using `super()`: Call the base class's `__init__` method using the `super()` function, which automatically refers to the base class.

class Chai:
    def __init__(self, type_, strength):
        self.type = type_
        self.strength = strength


# 1. Code Duplication
# Here, we are directly calling the base class's `__init__` method using the base class name.
# It is not recommended as it leads to code duplication and can cause maintenance issues if the base class's `__init__` method changes.
# class MasalaChai(Chai):
#     def __init__(self, type_, strength, spice_level):
#         self.type = type_
#         self.strength = strength
#         self.spice_level = spice_level


# 2. Using Base Class Name
# Here, we are calling the base class's `__init__` method using the base class name and `self`.
# This is a better approach than code duplication, but it still requires you to know the base class name.
# class MasalaChai(Chai):
#     def __init__(self, type_, strength, spice_level):
#         Chai.__init__(self, type_, strength)  # Call the base class's `__init__` method using the base class name
#         self.spice_level = spice_level


# 3. Using `super()`
# Here, we are calling the base class's `__init__` method using the `super()` function, which automatically refers to the base class.
# This is the recommended approach as it avoids code duplication and makes the code more maintainable.
class MasalaChai(Chai):
    def __init__(self, type_, strength, spice_level):
        super().__init__(type_, strength)  # Call the base class's `__init__` method using `super()`
        self.spice_level = spice_level





# So here is the summary of the three ways to access the base class's `__init__` method from a derived class in Python:
# 1. Code Duplication: Directly call the base class's `__init__` method using the base class name. Not recommended due to code duplication.
# 2. Using Base Class Name: Call the base class's `__init__` method using the base class name and `self`. Better than code duplication,
#    but requires knowing the base class name.
# 3. Using `super()`: Call the base class's `__init__` method using the `super()` function, which automatically refers to the base class.
#    The recommended approach as it avoids code duplication and makes the code more maintainable.