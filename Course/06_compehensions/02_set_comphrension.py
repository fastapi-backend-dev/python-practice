# Syntax for set comprehension:
# {expression for item in iterable if condition}
# favourite_fruits = ["Apple", "Mango", "Kiwi", "Mango", "Orange", "Apple", "Banana", "Kiwi"]
# unique_fruits = {fruit for fruit in favourite_fruits}
# print(unique_fruits)  # Output: {'Apple', 'Mango', 'Kiwi', 'Orange', 'Banana'}

favourite_colors = {
    "Krishna": ["Blue", "Black", "White"],
    "Kalyan": ["Red", "Green", "Blue"],
    "Gokul": ["Yellow", "Black", "White"],
    "Ganesh": ["Green", "Blue", "White"],
}

unique_colors = {c for color in favourite_colors.values() for c in color}
print(unique_colors)  # Output: {'Green', 'Yellow', 'Black', 'Red', 'Blue', 'White'}
