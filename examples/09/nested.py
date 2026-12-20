students = [
    {"name": "Sara", "scores": [90, 85]},
    {"name": "Ali", "scores": [70, 95]},
]
for s in students:
    print(s["name"], sum(s["scores"]) / len(s["scores"]))
print(students[1]["scores"][0])
