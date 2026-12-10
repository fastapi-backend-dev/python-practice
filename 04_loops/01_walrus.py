# value = 13
# if result := value % 5:
#     print(f"Value is not divisible by 5, remainder is {result}")

# available_sizes = ["S", "M", "L", "XL"]
# if (requested_size := input("Enter your requested size (S, M, L, XL): ")) in available_sizes:
#     print(f"Requested size {requested_size} is available.")
# else:
#     print(f"Requested size {requested_size} is not available.")

flavors = ["masala", "cardamom", "saffron", "cinnamon"]
print(f"Available flavors list: {flavors}")

while (flavor := input("Enter a flavor: ").lower()) not in flavors:
    print(f"Flavor '{flavor}' is not available. Please choose from the available flavors.")
else:
    print(f"Flavor '{flavor}' is available.")
