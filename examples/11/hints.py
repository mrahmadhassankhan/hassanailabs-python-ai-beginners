def describe(name: str, age: int = 0) -> str:
    return f"{name} is {age}"


print(describe("Sara", 25))
print(describe.__annotations__)
print(describe("Ali", "old"))
