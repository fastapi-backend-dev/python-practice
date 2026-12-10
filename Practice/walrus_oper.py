# Q1
# Chai Cup Budget Check: Given a cup price of ₹20 and a user's wallet_balance, use the walrus operator inside an if statement to
# calculate cups = wallet_balance // 20 and print "You can buy X cups" if cups >= 1, otherwise print "Insufficient balance".
# cup_price = 20
# wallet_balance = 15
# if (cups := wallet_balance // cup_price) >= 1:
#     print(f"You can buy {wallet_balance // cup_price} cups")
# else:
#     print("Insufficient balance")

# Q2
# Input Loop Until "exit": Write a while loop using the walrus operator (while (cmd := input(...)) != "exit":)
# that continuously reads user commands and prints "Running: <cmd>" until the user types "exit".
# while (user_input := input("Enter a command: ").lower()) != "exit":
#     print(f"Running command: {user_input}")

# Q3
# Password Length Validator: Ask for a password (or pass a string variable) and use the walrus operator inside an
# if condition to store length = len(password) and print "Valid (X chars)" if length >= 8, or "Too short (only X chars)" otherwise.
# password = input("Enter a password: ")
# if (chars := len(password)) >= 8:
#     print(f"Valid ({chars} chars)")
# else:
#     print(f"Too short (only {chars} chars)")

# Q4
# Discount Eligibility on Cart Total: Given a list of item prices [120, 250, 180],
# use the walrus operator inside an if statement to compute total = sum(prices) and
# print "Eligible for free delivery! Total: ₹X" if total >= 500.
# prices = [120, 170, 180]
# if (total_price := sum(prices)) >= 500:
#     print(f"Eligible for free delivery! Total: ₹{total_price}")


# Q5
# Filtering Long Words in a Loop: Given words = ["tea", "espresso", "chai", "cappuccino", "latte"],
# loop through the list and use the walrus operator inside an if statement to capture n = len(word) and print "<word> (n letters)"
# only for words with more than 4 letters.
# words = ["tea", "espresso", "chai", "cappuccino", "latte"]
# for word in words:
#     if (n := len(word)) > 4:
#         print(f"<{word}> ({n} letters)")
