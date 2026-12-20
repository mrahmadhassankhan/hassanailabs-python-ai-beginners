votes = {"red": 3, "blue": 5, "green": 1}
print(list(votes.keys()))
print(list(votes.values()))
for key, value in votes.items():
    print(f"{key}: {value}")
