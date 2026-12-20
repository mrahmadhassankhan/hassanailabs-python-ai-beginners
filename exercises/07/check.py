# Checks exercise 7. Run: python check.py   (checks starter.py)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _check import Check, same

c = Check(__file__)


@c.test("clean is 'hi!! can you summarise this, please?'")
def _():
    same(c.load().clean, "hi!! can you summarise this, please?", "clean")


@c.test("is_question is True")
def _():
    same(c.load().is_question, True, "is_question")


@c.test("no_punct is 'hi can you summarise this please'")
def _():
    same(c.load().no_punct, "hi can you summarise this please", "no_punct")


@c.test("words is the list of 6 words")
def _():
    same(c.load().words, ["hi", "can", "you", "summarise", "this", "please"], "words")


@c.test("first_word is 'hi' and last_word is 'please'")
def _():
    m = c.load()
    same(m.first_word, "hi", "first_word")
    same(m.last_word, "please", "last_word")


c.done()
