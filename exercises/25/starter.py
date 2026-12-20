# Exercise 25: retrieval for a simple RAG (retrieval-augmented generation)
# A chunk is a dict: {"source": "file.txt", "text": "one paragraph"}
# Replace each "raise NotImplementedError". Run: python check.py
import math
import re
from collections import Counter

STOP = {"a", "an", "and", "do", "how", "i", "is", "my", "of", "the", "to", "what"}


def words(text):
    """Return the words of text in lower case (use re.findall(r"[a-z0-9]+", ...)), without the words in STOP."""
    raise NotImplementedError


def cosine(a, b):
    """a and b are Counters of words. Return their cosine similarity:
    the sum of a[w] * b[w] over the words of a, divided by (the length of a) * (the length of b),
    where the length of a is math.sqrt of the sum of the squares of its counts. Return 0.0 if a length is 0."""
    raise NotImplementedError


def top_k(question, chunks, k=3):
    """Return the k chunks most similar to the question (compare Counter(words(...)) with cosine), best first.
    Leave out chunks with a score of 0. Keep the original order when scores are equal (sort is stable)."""
    raise NotImplementedError


def rag_answer(question, chunks, model_fn):
    """If top_k finds nothing, return "I don't know." WITHOUT calling the model.
    Otherwise return model_fn(prompt), where prompt is exactly:
    "Answer using only the context.\n\nContext:\n" + one line "[source] text" per found chunk, joined with "\n",
    + "\n\nQuestion: " + question"""
    raise NotImplementedError
