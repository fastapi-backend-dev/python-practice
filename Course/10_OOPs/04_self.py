# self - A reference to the instance of the class. It is used to access variables and methods associated with the instance.
# In easy words, self is a way for an object to refer to itself. It allows you to access the attributes and methods of the class
# from within the class itself.
class ChaiCup:
    size = 150 #ml

    # Here, self is used to refer to the instance of the class when calling the describe method.
    def describe(self):
        return f"This is a chai cup of size {self.size} ml."


cup1 = ChaiCup()

# Accessing the describe method using the instance.
# Here, cup1.describe() is equivalent to ChaiCup.describe(cup1), where cup1 is passed as the self parameter.
print(cup1.describe())
print(ChaiCup.describe(cup1))  # This is equivalent to cup1.describe(), but we are explicitly passing the instance.

cup2 = ChaiCup()
# Changing the size of cup2 to demonstrate that self refers to the specific instance.
cup2.size = 200
print(ChaiCup.describe(cup2))  # Output: This is a chai cup of size 200 ml.


# So, here's a summary of the key points about self:
# 1. self is a reference to the current instance of the class.
# 2. It is used to access instance variables and methods from within the class.
# 3. When you call a method on an instance, Python automatically passes the instance as the first argument to the method.
# 4. You can also call a method on the class itself, but you need to explicitly pass the instance as an argument.
# 5. self allows each instance of a class to maintain its own state and behavior, enabling object-oriented programming principles.
