# Exercise 18: use the standard library in an AI helper
# Replace each "raise NotImplementedError". Run: python check.py
import random
from collections import Counter, defaultdict, deque
from datetime import date


def top_words(text, n):
    """Return the n most common words of text (lower case) as a list of (word, count) pairs.
    Use Counter and its most_common method."""
    return Counter(text.lower().split()).most_common(n)


def group_by_label(rows):
    """rows is a list of (question, label) pairs. Return a dict from each label to the list of its
    questions, in order. Use defaultdict(list), and return it as a plain dict: dict(groups)."""
    groups = defaultdict(list)
    for question, label in rows:
        groups[label].append(question)
    return dict(groups)


def recent(messages, n):
    """Return a list of the last n messages, using deque(..., maxlen=n)."""
    return list(deque(messages, maxlen=n))


def days_until(today, deadline):
    """Both are date objects. Return how many days are left (deadline - today, in days)."""
    return (deadline - today).days


def pick_reply(options, weights, seed):
    """Call random.seed(seed), then return ONE option chosen with random.choices and the weights."""
    random.seed(seed)
    return random.choices(options, weights=weights)[0]
