# Checks exercise 5. Run: python check.py   (checks starter.py)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _check import Check

c = Check(__file__)


def reply_to(message):
    out = c.run(stdin=message + "\n")
    return out.replace("You: ", "").strip()


def expect(message, want, shown):
    got = reply_to(message)
    assert got == want, f"for the message {shown}, expected {want!r}, but got {got!r}"


@c.test("an empty message gets: Please type a message.")
def _():
    expect("", "Please type a message.", "'' (empty)")


@c.test("a message of 250 characters gets: Too long: please shorten it.")
def _():
    expect("a" * 250, "Too long: please shorten it.", "of 250 a's")


@c.test("'I want a refund' gets: Routing you to billing.")
def _():
    expect("I want a refund", "Routing you to billing.", "'I want a refund'")


@c.test("'hello there' gets: Sending your message to the AI.")
def _():
    expect("hello there", "Sending your message to the AI.", "'hello there'")


@c.test("the order is right: a long message that says refund is still too long")
def _():
    expect("refund " * 40, "Too long: please shorten it.", "of 280 characters with 'refund' in it")


c.done()
