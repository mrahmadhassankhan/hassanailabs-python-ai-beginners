# Checks exercise 6. Run: python check.py   (checks starter.py)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _check import Check

c = Check(__file__)


def lines(n):
    out = c.run(stdin=f"{n}\n").replace("How many requests? ", "")
    return [l for l in out.strip().split("\n") if l]


@c.test("for 3 requests, prints Request 1 of 3, Request 2 of 3, Request 3 of 3")
def _():
    got = [l for l in lines(3) if l.startswith("Request")]
    want = ["Request 1 of 3", "Request 2 of 3", "Request 3 of 3"]
    assert got == want, f"expected {want}, but got {got}"


@c.test("for 3 requests, the last line is Total tokens: 600")
def _():
    got = (lines(3) or [""])[-1]
    assert got == "Total tokens: 600", f"expected 'Total tokens: 600', but got {got!r}"


@c.test("for 5 requests, prints 5 request lines and Total tokens: 1500")
def _():
    out = lines(5)
    count = sum(1 for l in out if l.startswith("Request"))
    assert count == 5, f"expected 5 Request lines, but got {count}"
    assert out[-1] == "Total tokens: 1500", f"expected 'Total tokens: 1500', but got {out[-1]!r}"


@c.test("Total tokens is printed once, after the loop")
def _():
    count = sum(1 for l in lines(4) if l.startswith("Total"))
    assert count > 0, "Total tokens was not printed"
    assert count == 1, f"Total tokens was printed {count} times: un-indent the print so it is outside the loop"


c.done()
