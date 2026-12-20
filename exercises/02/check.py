# Checks exercise 2. Run: python check.py   (checks starter.py)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _check import Check, same

c = Check(__file__)


@c.test("bot_name is the text StudyBot")
def _():
    same(c.load().bot_name, "StudyBot", "bot_name")


@c.test("max_words is the number 40, not text")
def _():
    m = c.load()
    assert type(m.max_words) is int, f"max_words should be an int, but it is a {type(m.max_words).__name__}"
    same(m.max_words, 40, "max_words")


@c.test("prompt is: You are StudyBot. Answer in at most 40 words.")
def _():
    same(c.load().prompt, "You are StudyBot. Answer in at most 40 words.", "prompt")


@c.test("prompt is built with an f-string from the two variables")
def _():
    src = open(c.target, encoding="utf-8").read()
    line = [l for l in src.splitlines() if l.strip().startswith("prompt =")][-1]
    assert "f\"" in line or "f'" in line, "the prompt = line should start the text with f\" (an f-string)"
    assert "{bot_name}" in line and "{max_words}" in line, "use {bot_name} and {max_words} inside the f-string"


c.done()
