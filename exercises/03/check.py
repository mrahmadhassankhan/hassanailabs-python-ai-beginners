# Checks exercise 3. Run: python check.py   (checks starter.py)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _check import Check, same

c = Check(__file__)


@c.test("chars is the number of characters in text")
def _():
    m = c.load()
    same(m.chars, len(m.text), "chars")


@c.test("tokens is chars // 4, a whole number")
def _():
    m = c.load()
    same(m.tokens, len(m.text) // 4, "tokens")
    assert type(m.tokens) is int, f"tokens should be an int, not a {type(m.tokens).__name__} (use // not /)"


@c.test("minutes is 4 and left_over is 7")
def _():
    m = c.load()
    same(m.minutes, 4, "minutes")
    same(m.left_over, 7, "left_over")


@c.test("total is 7.05, rounded to 2 decimal places")
def _():
    same(c.load().total, 7.05, "total")
    assert "round(" in open(c.target, encoding="utf-8").read(), "use round(..., 2) for total"


c.done()
