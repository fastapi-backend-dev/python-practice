def perform_arithmetic_operations(num1, num2, oper):
    match oper:
        case "+":
            return f"{num1} + {num2} = {num1 + num2}"
        case "-":
            return f"{num1} - {num2} = {num1 - num2}"
        case "*":
            return f"{num1} * {num2} = {num1 * num2}"
        case "/":
            return f"{num1} / {num2} = {num1 / num2}" if num2 != 0 else "Division by zero not possible"
        case _:
            return f"Invalid operator"


try:
    number1 = float(input("Enter first number: "))
    number2 = float(input("Enter second number: "))
    operator = input("Enter operator (+, -, *, /): ")

    output  = perform_arithmetic_operations(number1, number2,operator)
    print(output)
except Exception as e:
    print(f"Error: {e}")
