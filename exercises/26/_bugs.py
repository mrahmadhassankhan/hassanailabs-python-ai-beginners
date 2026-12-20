"""Used by check.py only: a pytest plugin that swaps one function of wordtools for a broken copy,
to see whether your tests notice. You do not need to read this file."""
import os

import wordtools

BUGS = {
    "count_words": lambda text: len(text.split(" ")),
    "clean_label": lambda answer, labels: answer.lower() if answer.lower() in labels else "other",
    "word_limit": lambda words: f"in at most {words} words",
    "summarise": lambda text, model_fn: model_fn("Summarise: " + text),
    "summarise_text": lambda text, model_fn: model_fn("Summarise:").strip(),
}


def pytest_configure(config):
    bug = os.environ.get("WORDTOOLS_BUG", "")
    if bug:
        setattr(wordtools, bug.replace("_text", ""), BUGS[bug])
