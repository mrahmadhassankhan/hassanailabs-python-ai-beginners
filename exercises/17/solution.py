# Exercise 17: clean and rank AI data with comprehensions and a generator
# Replace each "raise NotImplementedError". Run: python check.py


def clean_questions(raw):
    """Return a list of the questions in raw, stripped and in lower case, leaving out empty ones.
    Use ONE list comprehension.  ["  Hi ", "", "OK"] gives ["hi", "ok"]."""
    return [q.strip().lower() for q in raw if q.strip()]


def word_counts(questions):
    """Return a dict from each question to its number of words. Use a dict comprehension."""
    return {q: len(q.split()) for q in questions}


def top_k(scores, k):
    """scores is a dict like {"doc1": 0.4, "doc2": 0.9}. Return a list of the k names with the
    highest scores, best first. Hint: sorted(scores, key=..., reverse=True), then a slice."""
    return sorted(scores, key=scores.get, reverse=True)[:k]


def stream_words(text):
    """A GENERATOR: yield the words of text one by one (use yield, not return)."""
    for word in text.split():
        yield word
