def average(scores):
    assert len(scores) > 0, "scores must not be empty"
    return sum(scores) / len(scores)


def load_age(text):
    try:
        return int(text)
    except ValueError as e:
        raise ValueError(f"bad age: {text!r}") from e


print(average([80, 90]))
try:
    average([])
except AssertionError as e:
    print("AssertionError:", e)
load_age("ten")
