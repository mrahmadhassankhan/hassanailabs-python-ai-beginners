def ask(question, /, *, temperature=0.7):
    return f"{question} (temperature {temperature})"


print(ask("Hi?"))
print(ask("Hi?", temperature=0.2))
