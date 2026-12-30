def countdown(n):
    if n == 0: # Base Case
        return

    print(n)
    countdown(n-1) # Recursive Case
countdown(5)