with open("notes.txt", "w", encoding="utf-8") as f:
    f.write("Python reads files.\n")
    f.write("AI apps read files too.\n")

with open("notes.txt", "a", encoding="utf-8") as f:
    f.write("This line was appended.\n")

with open("notes.txt", encoding="utf-8") as f:
    text = f.read()
print(text)

with open("notes.txt", encoding="utf-8") as f:
    lines = f.readlines()
print(len(lines), "lines. The first is:", lines[0].strip())

with open("notes.txt", "rb") as f:
    print(f.read(6))
