def sum_of_first_N_natural_number(N):
    if N == 1:
        return 1
    else:
        return N + sum_of_first_N_natural_number(N-1)


print(sum_of_first_N_natural_number(20))
