def multiplication_table(number):
    if not isinstance(number, int):
        raise TypeError("Input must be a integer")
    else:
        for i in range(1, 11):
            print(f"{number} x {i} = {number * i}")


try:
    multiplication_table(2.5)
except Exception as e:
    print(f"Error: {e}")
