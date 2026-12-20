"""Small helpers from our AI projects, collected in one file so we can test them."""
import json
from pathlib import Path


def estimate_tokens(text):
    """About 4 characters per token.

    >>> estimate_tokens("abcdefgh")
    2
    >>> estimate_tokens("")
    0
    """
    return len(text) // 4


def clean_label(answer, labels):
    """The model's label in lower case, or "other" if it is not one of labels."""
    label = answer.strip().strip(".").lower()
    return label if label in labels else "other"


def word_limit(words):
    """The length rule for a summary prompt."""
    if words < 1:
        raise ValueError("words must be at least 1")
    return f"in at most {words} words"


def save_history(history, path):
    Path(path).write_text(json.dumps(history), encoding="utf-8")


def load_history(path):
    path = Path(path)
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else []
