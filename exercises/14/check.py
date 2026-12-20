# Checks exercise 14. Run: python check.py   (checks starter.py)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _check import Check, same

c = Check(__file__)


@c.test("safe_int('42') is 42, and safe_int('forty') is the default")
def _():
    m = c.load()
    same(m.safe_int("42"), 42, "safe_int('42')")
    same(m.safe_int("forty"), 0, "safe_int('forty')")
    same(m.safe_int("2.5", default=-1), -1, "safe_int('2.5', default=-1)")


@c.test("check_temperature(0.7) returns 0.7 and accepts 0 and 2")
def _():
    m = c.load()
    same(m.check_temperature(0.7), 0.7, "check_temperature(0.7)")
    same(m.check_temperature(0), 0, "check_temperature(0)")
    same(m.check_temperature(2), 2, "check_temperature(2)")


@c.test("check_temperature(5) raises ValueError with the right message")
def _():
    m = c.load()
    try:
        m.check_temperature(5)
    except ValueError as e:
        same(str(e), "temperature must be between 0 and 2", "the message")
    else:
        raise AssertionError("check_temperature(5) should raise ValueError, but it returned normally")


def flaky(fails, answer="OK"):
    """A pretend model call that raises RateLimitError `fails` times, then answers."""
    m = c.load()
    state = {"calls": 0}

    def call():
        state["calls"] += 1
        if state["calls"] <= fails:
            raise m.RateLimitError("429")
        return answer
    return call, state


@c.test("ask_with_retry returns the answer after 2 rate-limit errors")
def _():
    call, state = flaky(2)
    same(c.load().ask_with_retry(call, tries=3), "OK", "the result")
    same(state["calls"], 3, "the number of calls")


@c.test("ask_with_retry gives up politely after all tries fail")
def _():
    call, state = flaky(10)
    same(c.load().ask_with_retry(call, tries=3), "Service busy, please try later.", "the result")
    same(state["calls"], 3, "the number of calls")


c.done()
