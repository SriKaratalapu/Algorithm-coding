
def power_n(x,n):
    if n == 1: return x
    return x * power_n(x,n-1)



print(power_n(2,4))