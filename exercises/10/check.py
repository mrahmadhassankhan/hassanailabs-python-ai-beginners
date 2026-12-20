# Checks exercise 10. Run: python check.py   (checks starter.py)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _check import Check, same

c = Check(__file__)


@c.test("build_prompt('What is RAG?', max_words=20) returns the right text")
def _():
    same(c.load().build_prompt("What is RAG?", max_words=20), "Answer in at most 20 words: What is RAG?", "the result")


@c.test("build_prompt uses 50 words when max_words is not given")
def _():
    same(c.load().build_prompt("Hi?"), "Answer in at most 50 words: Hi?", "the result")


@c.test("estimate_tokens returns len(text) // 4")
def _():
    m = c.load()
    same(m.estimate_tokens("abcdefghij"), 2, "estimate_tokens('abcdefghij')")
    same(m.estimate_tokens(""), 0, "estimate_tokens('')")


@c.test("fits returns True or False using the token estimate")
def _():
    m = c.load()
    same(m.fits("a" * 40, 10), True, "fits(40 characters, 10)")
    same(m.fits("a" * 44, 10), False, "fits(44 characters, 10)")


c.done()
