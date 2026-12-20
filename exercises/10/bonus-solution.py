# Bonus 10: two text tools.


def truncate(text, max_chars=20, end="..."):
    """Return text, cut to max_chars characters plus end if it is longer."""
    if len(text) <= max_chars:
        return text
    return text[:max_chars] + end


def chunk_count(text, size):
    """Return how many chunks of size characters text needs."""
    full, rest = divmod(len(text), size)
    return full + (1 if rest else 0)


print(truncate("Python makes AI apps easy to build"))
print(truncate("Hi"))
print(truncate(text="A longer sentence here", max_chars=8, end=" [more]"))
print(chunk_count("abcdefghij", size=4))
print(chunk_count("abcdefgh", size=4))
