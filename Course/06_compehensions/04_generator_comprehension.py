# Syntax for generator comprehension:
# (expression for item in iterable if condition)

daily_sales = [4, 12, 6, 3, 9, 15, 8, 11, 7, 10]
# total_cups = (sale for sale in daily_sales if sale > 8)
# print(total_cups)  # Output: <generator object <genexpr> at 0x7f8c1c2e4d30>
total_cups = sum(sale for sale in daily_sales if sale > 8)
print(total_cups)  # Output: 57
