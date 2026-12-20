# Exercise 10: three small functions for an AI app
# Replace each "raise NotImplementedError" line with real code. Run: python check.py


def build_prompt(question, max_words=50):
    """Return the text: Answer in at most <max_words> words: <question>"""
    return f"Answer in at most {max_words} words: {question}"


def estimate_tokens(text):
    """Return the number of characters in text divided by 4, rounded down."""
    return len(text) // 4


def fits(text, limit):
    """Return True if the estimated tokens of text are at most limit, else False.
    Use estimate_tokens: do not repeat its maths here."""
    return estimate_tokens(text) <= limit


if __name__ == "__main__":
    p = build_prompt("What is RAG?", max_words=20)
    print(p)
    print(estimate_tokens(p), "tokens, fits in 10:", fits(p, 10))
