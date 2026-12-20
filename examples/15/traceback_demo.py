def average(scores):
    return sum(scores) / len(scores)


def report(student):
    return f"{student['name']}: {average(student['scores']):.1f}"


print(report({"name": "Sara", "scores": [90, 80]}))
print(report({"name": "Ali", "scores": []}))
