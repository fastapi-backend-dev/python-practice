# A namespace in Python refers to a container where names are mapped to objects.
# It is a system that ensures that all the names in a program are unique and can be used without conflict.
# Namespaces are implemented as dictionaries that map names (keys) to objects (values).
# In simple terms, a namespace is a space that holds a collection of identifiers (names) and their corresponding objects.
class Chai:
    origin = "India"


# Here, we are accessing the 'origin' attribute of the Chai class using the class name itself.
# origin namespace is a class-level namespace, which means it is shared among all instances of the class.
print(Chai.origin)  # India

Chai.is_hot = True  # This creates an attribute 'is_hot' in the Chai class namespace.
print(Chai.is_hot)  # True

# Here, origin and is_hot belong to the class-level namespace of Chai, and they can be accessed using the class name.
# objects created from the Chai class will also have access to these attributes, as they are part of the class's namespace.
masala = Chai()  # Creating an instance of the Chai class.
print(f"masala.origin: {masala.origin}")  # India
print(f"masala.is_hot: {masala.is_hot}")  # True

masala.is_hot = False

# Here, even though we have changed the is_hot attribute for the masala instance, the class-level attribute remains unchanged.
# Because the instance attribute 'is_hot' is now shadowing the class attribute 'is_hot',
# the instance will use its own value instead of the class's value.
print(f"masala.is_hot: {masala.is_hot}")  # False
print(f"Chai.is_hot: {Chai.is_hot}")  # True

# Here, we are adding a new attribute 'flavor' to the masala instance.
# It is not part of the class-level namespace, but rather an instance-level namespace specific to the masala object.
masala.flavor = "Spicy"  # This creates an instance-level attribute 'flavor' for the masala object.

# So here is a summary of the namespaces:
# Class-level namespace (shared among all instances of the class):
# - origin: "India"
# - is_hot: True
# Instance-level namespace (specific to the masala object):
# - flavor: "Spicy"
