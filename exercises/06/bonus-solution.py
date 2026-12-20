# Bonus 6: a number pyramid with nested loops.
height = int(input("Height? "))

for row in range(1, height + 1):
    print(" " * (height - row), end="")
    for n in range(1, row + 1):          # up: 1, 2, ..., row
        print(n, end="")
    for n in range(row - 1, 0, -1):      # down: row - 1, ..., 1
        print(n, end="")
    print()
