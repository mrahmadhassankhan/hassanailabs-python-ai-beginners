def average(numbers):
    return sum(numbers) / len(numbers)


def grade(score):
    if score >= 80:
        return "A"
    elif score >= 60:
        return "B"
    return "C"


def report(name, scores):
    avg = average(scores)
    return f"{name}: {avg:.1f} ({grade(avg)})"


print(report("Sara", [90, 85, 77]))
print(report("Ali", [55, 62, 48]))
