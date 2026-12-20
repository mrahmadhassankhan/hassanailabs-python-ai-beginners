def build_prompt(history, question):
    lines = []
    for role, text in history:
        lines.append(f"{role}: {text}")
    lines.append("user: " + question)
    return "\n".join(lines[1:])


history = [("user", "Hi"), ("model", "Hello! How can I help?")]
print(build_prompt(history, "What is a bug?"))
