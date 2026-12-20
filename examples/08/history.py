history = []
history.append(("user", "Hi! What is Python?"))
history.append(("model", "A programming language that is easy to read."))
history.append(("user", "Is it used for AI?"))
for role, text in history:
    print(f"{role:>5}: {text}")
print(len(history), "messages")
recent = history[-2:]
print("Kept the last", len(recent), "messages, from", recent[0][0])
