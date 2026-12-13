class Chai:
    pass


class ChaiTime:
    pass


# This can be read in plain English as "Chai is a class of type 'type'".
# In Python, everything is an object, and classes themselves are instances of the 'type' metaclass.
print(type(Chai))  # <class 'type'>

ginger = Chai()

# This can be read in plain English as "ginger is an instance of the Chai class".
print(type(ginger))  # <class '__main__.Chai'>

# This can be read in plain English as "ginger is an instance of the Chai class".
print(ginger is Chai)  # True

# This can be read in plain English as "ginger is not an instance of the ChaiTime class".
print(ginger is ChaiTime)  # False
