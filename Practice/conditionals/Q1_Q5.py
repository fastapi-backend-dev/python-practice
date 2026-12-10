# Q1
# Chai Price Calculator: Calculate the total price given size
# ("small": ₹15, "medium": ₹25, "large": ₹35), extra_ginger(True/False, adds ₹5), and quantity. Apply a 10% discount if quantity >= 3.
# sizes = {"small": 15, "medium": 25, "large": 35}
# extra_ginger = 5
# requested_size = input("Enter chai cup size ('small', 'medium', 'large'): ").lower()
# wants_extra_ginger = input("Do you want extra ginger (yes/no): ").lower()
# quantity = int(input("How many cups do you want? "))
# price_with_or_without_ginger = sizes.get(requested_size) + extra_ginger if wants_extra_ginger == "yes" else sizes.get(requested_size)
# total_price = price_with_or_without_ginger * quantity
# final_price = total_price if quantity < 3 else total_price * 0.9
# print(final_price)

# Q2
# Delivery Fee Waiver System: Calculate delivery charges: ₹0 if order_amount >= 499 OR is_member is True;
# ₹25 if distance_km <= 4; otherwise ₹50. Print "Invalid Amount" if order_amount <= 0.


# Q3
# Smart Thermostat Controller: Given current_temp, target_temp, and window_open (boolean): print "HVAC Off (Window Open)" if the window
# is open; otherwise print "Heating" if current_temp < target_temp - 1, "Cooling" if current_temp > target_temp + 1, or "Ideal" otherwise.

# Q4
# Train Seat Berth Finder: Given a seat number (1 to 72), validate the range first (1 <= seat <= 72), then use seat % 8 to print "Lower",
# "Middle", "Upper", "Side Lower", or "Side Upper".

# Q5
# Snack Combo Deal Checker: Given drink and snack inputs: print "Out of Stock" if either item is "Burger", "Combo Applied (20% Off)"
# if the pair is ("Tea", "Samosa") or ("Coffee", "Sandwich"), and "Regular Billing" for any other valid combination.