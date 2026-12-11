# Syntax for list comprehension:
# [expression for item in iterable if condition]
# Here, expression is the value to be added to the new list,
# item is the current element from the iterable,
# and condition is an optional filter that determines whether the item should be included in the new list.

menu = [
    "Masala Chai",
    "Ginger Chai",
    "Iced Peach Chai",
    "Cardamom Chai",
    "Lemon Chai",
    "Black Chai",
    "Iced Lemon Chai",
]

iced_chai = [chai for chai in menu if "Iced" in chai]
print(iced_chai)  # Output: ['Iced Peach Chai', 'Iced Lemon Chai']
