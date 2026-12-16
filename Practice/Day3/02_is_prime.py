from math import sqrt


def is_prime(number):
    if not isinstance(number, int):
        raise TypeError("Input must be integer")
    elif number < 2:
        raise ValueError("Prime number are greater than or equal to 2")
    else:
        prime = True
        for i in range(2, int(sqrt(number))+1):
            if number % i == 0:
                prime = False
                break
    return prime


try:
    num = "avb"
    result = f"{num} is prime" if is_prime(num) else f"{num} is not prime"
    print(result)
except Exception as e:
    print(f"Error: {e}")
