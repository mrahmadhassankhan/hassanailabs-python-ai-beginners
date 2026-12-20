numbers = [1, 2, 3, 4, 5, 6]
squares = [n * n for n in numbers]
evens = [n for n in numbers if n % 2 == 0]
words = ["  AI ", "python", "  Data"]
clean = [w.strip().lower() for w in words]
lengths = {w: len(w) for w in clean}
first_letters = {w[0] for w in clean}
print(squares, evens)
print(clean)
print(lengths, sorted(first_letters))
grid = [[r * c for c in range(1, 4)] for r in range(1, 3)]
print(grid)
