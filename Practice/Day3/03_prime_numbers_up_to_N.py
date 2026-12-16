from math import sqrt


def all_prime_upto_N(N):
    if not isinstance(N, int):
        raise TypeError("Input must be integer")
    elif N < 2:
        raise ValueError("Prime number are greater than or equal to 2")
    else:
        primes = []
        for number in range(2, N+1):
            prime = True
            for i in range(2, int(sqrt(number))+1):
                if number % i == 0:
                    prime = False
                    break
            if prime:
                primes.append(number)
    return primes


try:
    print(all_prime_upto_N(50))
except Exception as e:
    print(f"Error: {e}")
