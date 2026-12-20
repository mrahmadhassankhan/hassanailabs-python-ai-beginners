# Bonus 4: a token usage report with aligned columns.
first = int(input("Tokens for request 1? "))
second = int(input("Tokens for request 2? "))
third = int(input("Tokens for request 3? "))
total = first + second + third

print(f"{'Request':<10}{'Tokens':>9}")
print(f"{'first':<10}{first:>9,}")
print(f"{'second':<10}{second:>9,}")
print(f"{'third':<10}{third:>9,}")
print("-" * 19)
print(f"{'total':<10}{total:>9,}")
