text = "  Hello!!   How do I learn PYTHON fast?  "
clean = text.strip().lower()
for mark in "!?.,":
    clean = clean.replace(mark, "")
tokens = clean.split()
print(tokens)
print(f"{len(tokens)} tokens")
MAX_CHARS = 20
joined = " ".join(tokens)
short = joined if len(joined) <= MAX_CHARS else joined[:MAX_CHARS] + "..."
print(short)
