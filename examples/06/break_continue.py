for n in range(1, 10):
    if n == 3:
        continue
    if n == 6:
        break
    print(n)
for n in [4, 8, 16]:
    if n % 2 == 1:
        print("Found an odd number:", n)
        break
else:
    print("No odd number found.")
