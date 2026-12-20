"""The code under test for exercise 26. It is correct: do not change it. Your job is to write the tests."""


def count_words(text):
    """The number of words in text."""
    return len(text.split())


def clean_label(answer, labels):
    """The model's label in lower case, without spaces or a final full stop; "other" if it is not in labels."""
    label = answer.strip().strip(".").lower()
    return label if label in labels else "other"


def word_limit(words):
    """The length rule for a summary prompt. words must be at least 1."""
    if words < 1:
        raise ValueError("words must be at least 1")
    return f"in at most {words} words"


def summarise(text, model_fn):
    """Ask model_fn for a summary of text and return the answer without spaces around it."""
    return model_fn("Summarise: " + text).strip()
