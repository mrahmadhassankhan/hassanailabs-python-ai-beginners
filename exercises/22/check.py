# Checks exercise 22. Run: python check.py   (checks starter.py)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _check import Check, same

c = Check(__file__)


def msg(role, text):
    return {"role": role, "parts": [{"text": text}]}


@c.test("add_message appends a message in Gemini's shape")
def _():
    history = []
    result = c.load().add_message(history, "user", "Hi")
    same(history, [msg("user", "Hi")], "history")
    same(result, None, "the return value (it should change the list and return nothing)")


@c.test("trim keeps the last messages and starts with a user message")
def _():
    m = c.load()
    history = [msg("user", "1"), msg("model", "2"), msg("user", "3"), msg("model", "4"), msg("user", "5")]
    same(m.trim(history, 3), [msg("user", "3"), msg("model", "4"), msg("user", "5")], "trim(history, 3)")
    same(m.trim(history, 4), [msg("user", "3"), msg("model", "4"), msg("user", "5")], "trim(history, 4)")
    same(len(history), 5, "the original history length (trim must not change it)")


@c.test("transcript writes You: and Bot: lines")
def _():
    same(c.load().transcript([msg("user", "Hi"), msg("model", "Hello!")]), "You: Hi\nBot: Hello!", "the transcript")


@c.test("chat_turn adds both messages and sends the trimmed history")
def _():
    seen = []

    def fake_model(messages):
        seen.append(len(messages))
        return f"answer {len(messages)}"
    history = [msg("user", "1"), msg("model", "2")]
    answer = c.load().chat_turn(history, "3", fake_model, max_messages=1)
    same(answer, "answer 1", "the answer")
    same(seen, [1], "the number of messages sent to the model")
    same(history[-2:], [msg("user", "3"), msg("model", "answer 1")], "the last two messages")


c.done()
