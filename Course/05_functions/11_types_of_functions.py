# def pure_function(x):
#     """
#     A pure function is a function where the return value is only determined by its input values,
#     without observable side effects.

#     Side effects mean that the function modifies some state or interacts with the outside world
#     (like modifying a global variable, printing to the console, or writing to a file).
#     In simple terms, side effects are any changes that a function makes outside of its own scope.

#     Observable side effects are those that can be seen or measured outside of the function, such as changing a global variable or
#     printing to the console.

#     A very simple example of a pure function is a function that takes a number and returns its double,
#     without modifying any external state or producing any side effects.

#     Analogy of a pure function: Think of a pure function like a vending machine. You put in a specific amount of money (input),
#     and you get a specific snack (output) without the machine changing its internal state or affecting anything else in the world.
#     The output is solely determined by the input, and there are no side effects.
#     """
#     return x * 2


x = 5


# This function takes an input y and adds it to the global variable x, changing its value.
# This is an example of an impure function because it has observable side effects (modifying the global variable x).
# This is not recommended in functional programming, as it can lead to unpredictable behavior and makes the function harder to reason about.
# def impure_function(y):
#     global x  # This function modifies a global variable, which is a side effect
#     x += y  # Modifying the global variable x
#     return x


# Recursion is a programming technique where a function calls itself in order to solve a problem.
# It is often used to solve problems that can be broken down into smaller, similar subproblems.
# Recursion can be a powerful tool for solving complex problems, but it can also lead to performance issues if not used carefully.
# def factorial(n):
#     """
#     This function calculates the factorial of a number n using recursion.
#     It is a pure function because it does not modify any external state and its output is solely determined by its input.
#     """
#     if n == 0 or n == 1:
#         return 1
#     else:
#         return n * factorial(n - 1)


# print(factorial(5))  # Output: 120


# lambda functions are anonymous functions defined using the lambda keyword.
# They can take any number of arguments but can only have one expression.
chai_types = ["light", "kadak", "ginger", "kadak"]
strong_chai = list(filter(lambda x: x == "kadak", chai_types))
print(strong_chai)  # Output: ['kadak', 'kadak']
