user = {"name": "Sara", "age": 25, "city": "Lagos"}
print(user["name"])
print(user.get("email"))
print(user.get("email", "no email"))
user["email"] = "sara@example.com"
user["age"] = 26
user.update({"city": "Accra", "plan": "free"})
print(user)
del user["plan"]
print(user.pop("email"), len(user), "age" in user)
