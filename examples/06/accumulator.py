total = 0
evens = 0
for n in range(1, 11):
    total += n
    if n % 2 == 0:
        evens += 1
print("Sum of 1 to 10:", total)
print("Even numbers:", evens)
