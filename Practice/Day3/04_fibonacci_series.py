def fibonacci_series(N):
    if not isinstance(N, int):
        raise TypeError("Number of term must be in integer")
    elif N < 0:
        raise ValueError("Number of terms should not be negative")
    else:
        a, b = 0, 1
        print(f"Fibonacci Series up to {N} terms:")
        print(f"{a} {b}", end=" ")
        for _ in range(2, N):
            a, b = a+b, a
            print(a, end=" ")


try:
    fibonacci_series(15)
except Exception as e:
    print(f"Error: {e}")
