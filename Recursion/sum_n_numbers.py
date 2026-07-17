def sum_n_numbers(n):
    if n == 1: return 1
    return n + sum_n_umbers(n-1)


print(sum_n_numbers(5))