"""Small text helpers for an AI app."""

GREETING = "Hello"


def clean(text):
    """Strip the spaces and lower the text."""
    return text.strip().lower()


def word_count(text):
    """Count the words in text."""
    return len(text.split())


if __name__ == "__main__":
    print("helpers.py was run directly")
    print(clean("  Testing  "), word_count("a b c"))
