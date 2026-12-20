# Checks exercise 18. Run: python check.py   (checks starter.py)
import os, random, sys
from datetime import date
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _check import Check, same

c = Check(__file__)


@c.test("top_words gives the most common words with their counts")
def _():
    same(c.load().top_words("The cat and the hat and THE bat", 2), [("the", 3), ("and", 2)], "the result")


@c.test("group_by_label groups the questions by label")
def _():
    rows = [("Where is it?", "shipping"), ("Refund?", "billing"), ("Late parcel", "shipping")]
    got = c.load().group_by_label(rows)
    same(got, {"shipping": ["Where is it?", "Late parcel"], "billing": ["Refund?"]}, "the result")
    assert type(got) is dict, f"return a plain dict (dict(groups)), not a {type(got).__name__}"


@c.test("recent keeps the last n messages")
def _():
    same(c.load().recent(["m1", "m2", "m3", "m4"], 3), ["m2", "m3", "m4"], "recent([...], 3)")


@c.test("days_until counts the days between two dates")
def _():
    same(c.load().days_until(date(2026, 12, 19), date(2027, 1, 1)), 13, "days_until(19 Dec 2026, 1 Jan 2027)")


@c.test("pick_reply is random but repeatable with the same seed")
def _():
    m = c.load()
    options, weights = ["yes", "no", "maybe"], [0.6, 0.3, 0.1]
    random.seed(3)
    want = random.choices(options, weights=weights)[0]
    same(m.pick_reply(options, weights, 3), want, "pick_reply(..., seed=3)")
    same(m.pick_reply(options, weights, 3), want, "a second call with seed=3")


c.done()
