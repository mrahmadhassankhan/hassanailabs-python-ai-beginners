def total(*args):
    print(args)
    return sum(args)


def profile(name, **kwargs):
    print(name, kwargs)


print(total(1, 2, 3))
profile("Sara", city="Lagos", plan="free")
words = ["Python", "is", "fun"]
print(*words)
options = {"sep": " | ", "end": "!\n"}
print("a", "b", **options)
