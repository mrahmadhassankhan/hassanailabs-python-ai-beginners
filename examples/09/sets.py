tags = {"python", "ai", "python", "web"}
print(sorted(tags), len(tags))
tags.add("data")
tags.remove("web")
print(sorted(tags))
a = {"python", "ai", "sql"}
b = {"ai", "excel", "python"}
print(sorted(a | b))
print(sorted(a & b), sorted(a - b))
emails = ["a@x.com", "b@x.com", "a@x.com"]
print(len(set(emails)), "unique emails, no duplicates")
print("read" in frozenset({"read", "write"}))
