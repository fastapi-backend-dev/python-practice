def power(base, exp):
    prod = 1
    for _ in range(exp):
        prod *= base
    return prod


print(power(25, 2))
