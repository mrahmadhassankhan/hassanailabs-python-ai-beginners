size = 4
for row in range(1, size + 1):
    print("*" * row)
for row in range(1, size + 1):
    print(" " * (size - row) + "*" * (2 * row - 1))
for row in range(1, 4):
    for col in range(1, 4):
        print(row * col, end="\t")
    print()
