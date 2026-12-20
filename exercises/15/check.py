# Checks exercise 15. Run: python check.py   (checks starter.py)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _check import Check, same

c = Check(__file__)
HISTORY = [("user", "Hi"), ("model", "Hello!")]


@c.test("build_prompt keeps the first message")
def _():
    out = c.load().build_prompt(HISTORY, "Why?")
    assert out.startswith("user: Hi"), f"the prompt should start with 'user: Hi', but it starts with {out[:20]!r}"


@c.test("build_prompt gives all three lines in order")
def _():
    same(c.load().build_prompt(HISTORY, "Why?"), "user: Hi\nmodel: Hello!\nuser: Why?", "the prompt")


@c.test("total_tokens([10, 20, 30]) is 60")
def _():
    same(c.load().total_tokens([10, 20, 30]), 60, "total_tokens([10, 20, 30])")


@c.test("last_messages(history, 2) gives the last 2 messages")
def _():
    m = c.load()
    same(m.last_messages(HISTORY, 2), HISTORY, "last_messages(history, 2)")
    same(m.last_messages([1, 2, 3, 4], 1), [4], "last_messages([1, 2, 3, 4], 1)")


c.done()
