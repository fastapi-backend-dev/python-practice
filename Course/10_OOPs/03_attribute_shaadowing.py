# In python, attribute shadowing occurs when an instance variable (attribute) has the same name as a class variable (attribute).
# In such cases, the instance variable "shadows" or overrides the class variable for that particular instance.
class  Chai:
    temperature = "hot"
    strength = "strong"


cutting = Chai()

cutting.temperature = "cold"  # This creates an instance variable 'temperature' for the 'cutting' object, shadowing the class variable.
cutting.cup = "ceramic"  # This creates an instance variable 'cup' for the 'cutting' object.
print(f"cutting.temperature: {cutting.temperature}")  # Output: cold
print(f"cutting.cup: {cutting.cup}")  # Output: ceramic
print(f"Chai.temperature: {Chai.temperature}")  # Output: hot

del cutting.temperature  # This deletes the instance variable 'temperature' from the 'cutting' object.
print(f"cutting.temperature after deletion: {cutting.temperature}")  # Output: hot (falls back to class variable)

del cutting.cup  # This deletes the instance variable 'cup' from the 'cutting' object.
print(f"cutting.cup after deletion: {cutting.cup}")  # Output: AttributeError (since 'cup' is not defined in the class)

# So in summary:
# 1. When an instance variable has the same name as a class variable, the instance variable shadows the class variable for that instance.
# 2. Deleting the instance variable allows access to the class variable again.
# 3. If an instance variable is deleted and it does not exist in the class, accessing it will raise an AttributeError.
# 4. Example of attribute shadowing is shown in the code above, where the instance variable 'temperature' shadows
# the class variable 'temperature' for the 'cutting' object.
# 5. The instance variable 'cup' is unique to the 'cutting' object and does not exist in the class,
# so deleting it results in an AttributeError when trying to access it afterward.
