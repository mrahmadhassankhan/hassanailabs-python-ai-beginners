def countdown(n):
    if n == 0:
        print("Lift off!")
        return
    print(n)
    countdown(n - 1)


def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


countdown(3)
print(factorial(5))
