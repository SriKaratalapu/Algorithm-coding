
def count_digits(n):
    if n < 10: return 1
    return 1 + count_digits(n//10)

print(count_digits(1234))
print(count_digits(1))
print(count_digits(1234567890))