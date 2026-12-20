# Exercise 6: a request counter with a token total
# Run: python check.py   (it types 3, then 5, for you)

n = int(input("How many requests? "))

# 1. With a for loop and range, print one line per request:
#    Request 1 of 3
#    Request 2 of 3
#    Request 3 of 3

# 2. Request number i uses 100 * i tokens (100, 200, 300, ...).
#    Add them up in the loop (start total at 0, then total += ...),
#    and after the loop print:  Total tokens: 600
total = 0
for i in range(1, n + 1):
    print(f"Request {i} of {n}")
    total += 100 * i
print(f"Total tokens: {total}")
