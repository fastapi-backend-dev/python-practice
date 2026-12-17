def is_prime(number):
    if not isinstance(number, int):
        raise  TypeError("Input must be integer")
    elif number < 2:
        raise ValueError("Prime number starts from 2")
    else:
        prime = True
        for i in range(2, int(number ** (1/2))+1):
            if number % i == 0:
                prime = False
                break
        return prime


def all_primes_between_n1_and_n2(n1, n2):
    if not isinstance(n1, int) or not isinstance(n2, int):
        raise TypeError("Upper and lower limit must be integer")
    elif n2 <= n1:
        raise ValueError("Upper value must be greater than lower value")
    else:
        return [num for num in range(n1, n2+1) if is_prime(num)]


try:
    print(all_primes_between_n1_and_n2(2, 25))
except Exception as e:
    print(f"Error: {e}")

