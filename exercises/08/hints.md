# Exercise 8 hints

1. A tuple goes inside `append` with its own brackets: `history.append(("user", "Thanks!"))`.
2. Loop with unpacking: `for role, text in history:` gives you both parts of each tuple. Add 1 when `role == "user"`.
3. A negative slice counts from the end: `history[-3:]`. For `lines`, start with `[]` and `append` an f-string in a loop.
