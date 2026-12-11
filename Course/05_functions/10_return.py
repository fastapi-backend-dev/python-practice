# def make_chai():
#     print("Here's your chai!")


# print(make_chai())


# Example of a function that returns None.
# def func1():
#     pass  # This function does nothing and returns None by default


# print(func1())  # Output: None


# Example of a function that returns a value.
# def func2():
#     return "Hello, World!"  # This function returns a string


# print(func2())  # Output: Hello, World!


# Example of a function that returns early from the function using the return statement.
# def func3(number):
#     if number < 0:
#         return "Number is negative"
#     return "Number is positive"
#     print("This line will never be executed")  # This line will never be executed


# print(func3(-5))  # Output: Number is negative
# print(func3(10))  # Output: Number is positive


# Example of a function that returns multiple values using a tuple.
def func4():
    return 1, 2, 3, 4  # This function returns a tuple containing four values


a, b, c, _ = func4()  # Unpacking the returned tuple into three variables
print(f"a: {a}, b: {b}, c: {c}")  # Output: a: 1, b: 2, c: 3
