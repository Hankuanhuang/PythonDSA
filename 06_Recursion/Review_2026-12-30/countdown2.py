def countdown(n):
    if n == 0:
        return

    print(n) # Recursive call
    countdown(n-1)
    print(n) # Unwinding

countdown(3)