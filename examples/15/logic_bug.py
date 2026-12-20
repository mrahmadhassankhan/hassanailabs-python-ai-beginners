prices = [10, 20, 30]
total = 0
for price in prices:
    total = price          # bug: this replaces total instead of adding
print("Total:", total)
