def factorial(n):
    if n==0: #Base Case
        return 1

    return n * factorial(n-1) # Recursive Case
print(factorial(5))
