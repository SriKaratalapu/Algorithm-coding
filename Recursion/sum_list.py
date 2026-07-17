# Write a recursive function sum_list(lst)
#  that sums a list without using sum() or loops.


def sum_n_list(lst):
    if not lst:
        return 0
    return lst[0] + sum_n_list(lst[1:])
lst = []
print(sum_n_list(lst))