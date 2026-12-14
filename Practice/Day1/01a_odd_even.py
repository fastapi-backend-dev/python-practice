def is_even_odd(number):
    if not isinstance(number, int):
        raise TypeError("Input must be an integer")
    return "Even" if number % 2 == 0 else "Odd"


numbers = [21, -4, 8, "abc", -5, 0, 1]

# try:
#     for num in numbers:
#         result = is_even_odd(num)
#         print(f"{num} is {result}")
# except TypeError as e:
#     print(f"Error: {e}")

for num in numbers:
    try:
        result = is_even_odd(num)
        print(f"{num} is {result}")
    except TypeError as e:
        print(f"Error: {e}")