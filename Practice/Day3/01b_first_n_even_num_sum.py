def sum_of_N_even_numbers(n):
    if not isinstance(n, int):
        raise TypeError("Number of term must be in integer")
    elif n < 0:
        raise ValueError("Number of terms should not be negative")
    return n * (n + 1)


try:
    print(sum_of_N_even_numbers("abv"))
except Exception as e:
    print(f"Error: {e}")
