# def apply_discount(price: float, discount: float) -> float:
#     if price < 0:
#         raise ValueError("Price cannot be negative.")
#     if discount < 0 or discount > 100:
#         raise ValueError("Discount must be between 0 and 100.")

#     discount_amount = price * (discount / 100)
#     return round(price - discount_amount, 2)


# print(apply_discount(100, 20))  # Output: 80.0
# print(apply_discount(50, 10))   # Output: 45.0
# print(apply_discount(215, 25))  # Output: 161.25

# Quick Exercise 1
def format_username(raw_name: str) -> str:
    if not raw_name:
        raise ValueError("Username cannot be empty.")

    formatted_name = raw_name.strip().lower()
    return formatted_name.replace(" ", "_")


print(format_username("  John Doe  "))  # Output: "john_doe"
print(format_username(""))      # Raises ValueError: "Username cannot be empty."
