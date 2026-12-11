# Syntax for dictionary comprehension:
# {key_expression: value_expression for item in iterable if condition}

tea_prices_inr = {
    "Masala Tea": 20,
    "Green Tea": 30,
    "Black Tea": 25,
    "Lemon Tea": 35,
    "Elaichi Tea": 40,
}

tea_prices_usd = {tea: round(inr_price / 92.34, 2) for tea, inr_price in tea_prices_inr.items()}
print(tea_prices_usd)  # Output: {'Masala Tea': 0.2167, 'Green Tea': 0.3246, 'Black Tea': 0.2708, 'Lemon Tea': 0.3792, 'Elaichi Tea': 0.4331}
