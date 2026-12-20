# Checks exercise 8. Run: python check.py   (checks starter.py)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _check import Check, same

c = Check(__file__)


@c.test("history has 5 messages and ends with ('user', 'Thanks!')")
def _():
    h = c.load().history
    same(len(h), 5, "the length of history")
    same(h[-1], ("user", "Thanks!"), "the last message")


@c.test("user_count is 3")
def _():
    same(c.load().user_count, 3, "user_count")


@c.test("recent holds the last 3 messages")
def _():
    m = c.load()
    same(m.recent, m.history[-3:] if len(m.history) == 5 else "the last 3 of 5 messages", "recent")


@c.test("lines is a list of 5 strings like 'user: Hi!'")
def _():
    lines = c.load().lines
    same(len(lines), 5, "the length of lines")
    same(lines[0], "user: Hi!", "lines[0]")
    same(lines[-1], "user: Thanks!", "lines[-1]")


c.done()
