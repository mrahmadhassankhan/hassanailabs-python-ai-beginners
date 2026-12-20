# Checks exercise 16. Run: python check.py   (checks starter.py)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _check import Check, same

c = Check(__file__)


def new():
    conv = c.load().Conversation("You are a helpful tutor.")
    return conv


@c.test("Conversation('...') stores the system prompt and an empty list")
def _():
    conv = new()
    same(conv.system_prompt, "You are a helpful tutor.", "system_prompt")
    same(conv.messages, [], "messages")


@c.test("add appends (role, text), and refuses a role like 'robot'")
def _():
    conv = new()
    conv.add("user", "Hi")
    conv.add("model", "Hello!")
    same(conv.messages, [("user", "Hi"), ("model", "Hello!")], "messages")
    try:
        conv.add("robot", "beep")
    except ValueError as e:
        same(str(e), "role must be user or model", "the error message")
    else:
        raise AssertionError("add('robot', ...) should raise ValueError")


@c.test("last(2) gives the last two messages")
def _():
    conv = new()
    for i in range(4):
        conv.add("user", f"m{i}")
    same(conv.last(2), [("user", "m2"), ("user", "m3")], "last(2)")


@c.test("as_prompt puts the system prompt first, then one line per message")
def _():
    conv = new()
    conv.add("user", "Hi")
    conv.add("model", "Hello!")
    same(conv.as_prompt(), "You are a helpful tutor.\nuser: Hi\nmodel: Hello!", "as_prompt()")


@c.test("len() and str() work")
def _():
    conv = new()
    conv.add("user", "Hi")
    same(len(conv), 1, "len(conversation)")
    same(str(conv), "Conversation with 1 messages", "str(conversation)")


c.done()
