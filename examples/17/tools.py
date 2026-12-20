names = ["Sara", "Ali", "Mina"]
scores = [91, 78, 85]
for i, name in enumerate(names, start=1):
    print(i, name)
for name, score in zip(names, scores):
    print(f"{name}: {score}")
print(sorted(zip(names, scores), key=lambda p: p[1], reverse=True))
print(list(map(str.upper, names)), list(filter(lambda s: s >= 80, scores)))
print(any(s < 80 for s in scores), all(s > 50 for s in scores))
print(sum(s * 2 for s in scores))
first, *rest = names
print(first, rest)
