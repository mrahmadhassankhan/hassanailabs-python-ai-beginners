# Checks exercise 17. Run: python check.py   (checks starter.py)
import os, sys, types
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _check import Check, same

c = Check(__file__)


@c.test("clean_questions strips, lowers and drops empty questions")
def _():
    same(c.load().clean_questions(["  Where is my ORDER? ", "", "   ", "Refund"]), ["where is my order?", "refund"], "the result")


@c.test("word_counts maps each question to its number of words")
def _():
    same(c.load().word_counts(["where is it", "refund"]), {"where is it": 3, "refund": 1}, "the result")


@c.test("top_k returns the k best names, best first")
def _():
    m = c.load()
    scores = {"doc1": 0.4, "doc2": 0.9, "doc3": 0.1, "doc4": 0.7}
    same(m.top_k(scores, 2), ["doc2", "doc4"], "top_k(scores, 2)")
    same(m.top_k(scores, 1), ["doc2"], "top_k(scores, 1)")


@c.test("stream_words is a generator that yields the words")
def _():
    g = c.load().stream_words("AI streams words")
    assert isinstance(g, types.GeneratorType), f"stream_words should return a generator (use yield), not a {type(g).__name__}"
    same(next(g), "AI", "the first word")
    same(list(g), ["streams", "words"], "the rest")


c.done()
