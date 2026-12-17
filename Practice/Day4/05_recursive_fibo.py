def Nth_fibo_term(N):
    if N == 1: return 0
    elif N == 2: return 1
    else: return Nth_fibo_term(N-1) + Nth_fibo_term(N-2)

print(Nth_fibo_term(12))

# 1  2  3  4  5  6  7  8  9  10  11  12
# 0  1  1  2  3  5  8 13 21  34  55  89
