# Print n numbers from 1 to N
def print_n_numbers(n):
    #print(n)
    if n == 1 :
        return print(1,end=' ')
    print_n_numbers(n-1)
    print(n,end= ' ')
    
    

print_n_numbers(5)
print("\n")
print_n_numbers(100)
print("\n")

def print_n_numbers_reverse(n):

    if n <= 0 : return
    print(n,end=' ')
    print_n_numbers_reverse(n-1)
    
print_n_numbers_reverse(5)
print("\n")
