# Exercise 11: a tool runner, like the ones AI agents use
# Replace each "raise NotImplementedError" with real code. Run: python check.py


def word_count(text: str) -> int:
    return len(text.split())


def shout(text: str) -> str:
    return text.upper()


TOOLS = {"word_count": word_count, "shout": shout}


def run_tool(name: str, **kwargs):
    """Call the tool called name from TOOLS with the keyword arguments.
    If name is not in TOOLS, return the text: Unknown tool: <name>"""
    if name not in TOOLS:
        return f"Unknown tool: {name}"
    return TOOLS[name](**kwargs)


def total_tokens(*counts: int) -> int:
    """Return the sum of any number of token counts: total_tokens(10, 20, 5) is 35."""
    return sum(counts)


def best_first(results: list) -> list:
    """results is a list of (text, score) tuples.
    Return a NEW list sorted by score, highest first (use sorted with key= and a lambda)."""
    return sorted(results, key=lambda r: r[1], reverse=True)
