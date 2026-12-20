# Checks exercise 11. Run: python check.py   (checks starter.py)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _check import Check, same

c = Check(__file__)


@c.test("run_tool('word_count', text='a b c') returns 3")
def _():
    same(c.load().run_tool("word_count", text="a b c"), 3, "the result")


@c.test("run_tool('shout', text='hi') returns 'HI'")
def _():
    same(c.load().run_tool("shout", text="hi"), "HI", "the result")


@c.test("run_tool('search') returns 'Unknown tool: search'")
def _():
    same(c.load().run_tool("search", query="x"), "Unknown tool: search", "the result")


@c.test("total_tokens adds any number of counts")
def _():
    m = c.load()
    same(m.total_tokens(10, 20, 5), 35, "total_tokens(10, 20, 5)")
    same(m.total_tokens(), 0, "total_tokens()")


@c.test("best_first sorts by score, highest first, without changing the original")
def _():
    data = [("a", 0.2), ("b", 0.9), ("c", 0.5)]
    copy = list(data)
    same(c.load().best_first(data), [("b", 0.9), ("c", 0.5), ("a", 0.2)], "the result")
    same(data, copy, "the original list")


c.done()
