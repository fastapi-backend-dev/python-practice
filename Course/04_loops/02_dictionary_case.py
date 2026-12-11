users = [
    {"id": 1, "name": "Krishna", "total": 250, "coupon": "P45"},
    {"id": 2, "name": "Kalyan", "total": 320, "coupon": "P15"},
    {"id": 3, "name": "Gokul", "total": 750, "coupon": "F125"},
    {"id": 4, "name": "Ganesh", "total": 400, "coupon": "F100"}
]

discounts = {
    "P45": (0.45, 0),
    "P15": (0.15, 0),
    "F125": (0.10, 125),
    "F100": (0.0, 100)
}

for user in users:
    coupon_code = user.get("coupon")
    percentage, fixed = discounts.get(coupon_code, "No coupon code available...")
    discount = user["total"] * percentage + fixed
    print(f"User with id {user['id']} and name {user['name']} has paid a total of {user['total']}, and got a discount" \
          f" of Rs. {discount} for next purchase...")
