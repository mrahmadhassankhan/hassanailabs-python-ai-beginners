# Checks exercise 4. Run: python check.py   (checks starter.py)
# The check types two answers for you: "black holes", then "30".
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _check import Check

c = Check(__file__)


def out(stdin="black holes\n30\n"):
    return c.run(stdin=stdin)


@c.test("asks Topic? and How many words?")
def _():
    o = out()
    assert "Topic? " in o, "the question 'Topic? ' was not shown (use input(\"Topic? \"))"
    assert "How many words? " in o, "the question 'How many words? ' was not shown"


@c.test("prints: Explain black holes in 30 words.")
def _():
    assert "Explain black holes in 30 words." in out(), "the prompt line is missing or different"


@c.test("prints: With a margin: 40 (words is a number)")
def _():
    assert "With a margin: 40" in out(), "expected 'With a margin: 40'. Did you turn the answer into an int?"


@c.test("works with other answers too (Python, 5)")
def _():
    o = out("Python\n5\n")
    assert "Explain Python in 5 words." in o and "With a margin: 15" in o, "use the answers, not fixed text"


c.done()
