scores = [72, 95, 58, 88]
print(sorted(scores), scores)
scores.sort()
print(scores)
scores.sort(reverse=True)
print(scores)
print(sum(scores), min(scores), max(scores))
print(scores.index(88), [1, 2, 2, 3].count(2))
print(sorted(["bob", "Alice", "carol"]))
