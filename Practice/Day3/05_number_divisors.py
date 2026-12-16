def divisors_of(number):
    if not isinstance(number, int):
        raise TypeError("Input must be integer")
    elif number < 0:
        raise ValueError("Number must be positive")
    else:
        return [1] + [
            factor for factor in range(2, number)
            if number % factor == 0
        ] + [number]


try:
    print(divisors_of(-45))
except Exception as e:
    print(f"Error: {e}")
