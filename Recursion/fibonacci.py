# Write recursive fibonacci(n) (plain, no memoization) 
# — then time fibonacci(30) and notice how slow it is.
import time

def fibonacci(n):
    
    if n ==0 :
        return 0
    
    elif n ==1 : 
        return 1
    
    
    return fibonacci(n-1) + fibonacci(n-2)
start = time.perf_counter()
print(fibonacci(30))
end = time.perf_counter()

print(f"Result: {end -start}")