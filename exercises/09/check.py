# Checks exercise 9. Run: python check.py   (checks starter.py)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _check import Check, same

c = Check(__file__)
WORDS = "ai helps people and people build ai tools for people".split()


@c.test("counts has every word and how often it appears")
def _():
    want = {}
    for w in WORDS:
        want[w] = want.get(w, 0) + 1
    same(c.load().counts, want, "counts")


@c.test("vocab is the set of 7 unique words")
def _():
    v = c.load().vocab
    assert isinstance(v, set), f"vocab should be a set, but it is a {type(v).__name__}"
    same(v, set(WORDS), "vocab")


@c.test("most_common is 'people'")
def _():
    same(c.load().most_common, "people", "most_common")


@c.test("ids numbers the words 0 to 6 in alphabetical order")
def _():
    want = {w: i for i, w in enumerate(sorted(set(WORDS)))}
    same(c.load().ids, want, "ids")


c.done()
