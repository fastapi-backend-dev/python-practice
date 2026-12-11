# def build_user_filter(role: str, is_active: bool=True, **extra_filters) -> dict:
#     """
#     Build a user filter based on role, active status, and additional filters.

#     Parameters:
#     - role (str): The role of the user (e.g., 'admin', 'user').
#     - is_active (bool): Whether the user is active. Defaults to True.
#     - **extra_filters: Additional keyword arguments for filtering.
    
#     - Returns:
#     - dict: A dictionary representing the user filter.
#     """
#     filtered_dict = {
#         "role": role,
#         "is_active": is_active,
#     }

#     filtered_dict.update(extra_filters)
#     return filtered_dict


# # Example usage:
# user_filter1 = build_user_filter("admin", is_active=False, department="IT", location="NY")
# print(user_filter1)

# user_filter2 = build_user_filter("developer", department="Engineering")
# print(user_filter2)

# Quick Exercise 2
# Write a function sum_prices(*prices: float, tax_rate: float = 0.0) -> float that adds any number of item prices and
# applies tax_rate (for example, 0.18 for 18%).
def sum_prices(*prices: float, tax_rate: float = 0.0) -> float:
    total = 0.0
    for price in prices:
        total += price
    tax_amount = total * tax_rate
    return total + tax_amount

print(sum_prices(100, 120, 45, 90, 75))
print(sum_prices(100, 120, 45, 90, 75, tax_rate=0.35))
