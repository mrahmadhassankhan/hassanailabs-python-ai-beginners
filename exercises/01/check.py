# Checks exercise 1. Run: python check.py   (checks starter.py)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _check import Check

c = Check(__file__)


def lines():
    return c.run().strip().split("\n")


@c.test("prints three lines")
def _():
    got = len(lines())
    assert got == 3, f"expected 3 lines, but your file printed {got}"


@c.test("the lines start with Name:, Goal: and Question:")
def _():
    out = lines() + ["", "", ""]
    for i, start in enumerate(["Name: ", "Goal: ", "Question: "]):
        assert out[i].startswith(start), f"line {i + 1} must start with {start!r}, but it is {out[i]!r}"


@c.test("every ____ blank is filled in")
def _():
    assert "____" not in c.run(), "a ____ blank is still in your output"


@c.test("the question ends with a question mark")
def _():
    last = lines()[-1]
    assert last.endswith("?"), f"the last line should end with ?, but it is {last!r}"


c.done()
