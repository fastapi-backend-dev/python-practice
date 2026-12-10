sugar_amount = 2
print(f"Initial sugar amount: {sugar_amount} teaspoons")
print(f"ID of 'suga_amount' variable before reassignment is: {id(sugar_amount)}")

sugar_amount = 12
print(f"Second Initial sugar amount: {sugar_amount} teaspoons")
print(f"ID of 'suga_amount' variable after reassignment is: {id(sugar_amount)}")

print(f"ID of '2' is: {id(2)}")
print(f"ID of '12' is: {id(12)}")
