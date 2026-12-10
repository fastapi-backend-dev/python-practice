# Q1
# Chai Size Price Lookup: Create a dictionary mapping "small" → 15, "medium" → 25, and "large" → 35.
# Given a size string (e.g., "medium"), use .get() to print the price, defaulting to "Invalid size" if not found.
# d = {"small": 15, "medium": 25, "large": 35}
# size = "test"
# price = d.get(size, "Invalid size")
# print(price)

# Q2
# Basic Math Operation Dispatcher: Create a dictionary mapping "add", "sub", "mul", and "div" to their corresponding results
# (or simple lambda functions) for two numbers a = 10 and b = 5. Use .get() to fetch the result for a
# given operation, returning "Unknown operation" as the default.
# operators = {
#     "add": lambda x, y: x + y,
#     "sub": lambda x, y: x - y,
#     "mul": lambda x, y: x * y,
#     "divide": lambda x, y: x / y if y != 0 else None

# }
# a, b = 10, 5
# operator = "lower"
# print(operators[operator](a, b))
# result = operators.get(operator)
# answer = result(a, b) if result else "Unkown Operation"
# print(answer)

# Q3
# HTTP Status Code Message: Build a dictionary for common status codes (200: "OK", 404: "Not Found", 500: "Server Error").
# Given an integer status_code, use .get() to print the matching message or "Unhandled Status Code" if missing.
# codes = {200: "OK", 404: "Not Found", 500: "Server Error"}
# status_code = 400
# print(codes.get(status_code, "Unhandled Status Code"))

# Q4
# Day-of-Week Schedule Lookup: Map day names ("Monday" through "Sunday") to activities
# (e.g., "Monday": "Arrays", "Tuesday": "Strings", ..., "Sunday": "Rest"). Given a day string, use .get()
# to print today's study topic, defaulting to "Invalid day".
# days = {
#     "Monday": "Lists",
#     "Tuesday": "Tuples",
#     "Wednesday": "Lambda Function",
#     "Thrusday": "Map, Filter and Reduce",
#     "Friday": "OOP",
#     "Saturday": "Inheritance",
#     "Sunday": "Rest"
# }
# print(days.get("May", "Invalid Day"))

# Q5
# Traffic Light Action System: Create a dictionary mapping "red" → "Stop", "yellow" → "Slow Down", and "green" → "Go".
# Normalize a user's signal string with .lower() and use .get() to print the required action or "Malfunctioning Signal" if unrecognized.
d = {
    "red": "Stop",
    "yellow": "Slow Down",
    "green": "Go"
}
user_input = input("Enter a signal: ").lower()
result = d.get(user_input, "Malfunctioning signal")
print(result)
