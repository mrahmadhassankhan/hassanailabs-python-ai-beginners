# Checks exercise 27. Run: python check.py   (checks starter.py)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _check import Check, same

c = Check(__file__)
LEAVE = {"source": "holidays.txt", "text": "Everyone gets 24 days of paid leave."}
LAPTOP = {"source": "laptop.txt", "text": "A broken laptop goes to the IT desk."}
CHUNKS = [LEAVE, LAPTOP]


def msg(role, text):
    return {"role": role, "parts": [{"text": text}]}


@c.test("build_question puts each chunk with its source before the question")
def _():
    got = c.load().build_question("Paid leave?", [(0.9, LEAVE), (0.2, LAPTOP)])
    same(got, "Context:\n[holidays.txt] Everyone gets 24 days of paid leave.\n[laptop.txt] A broken laptop goes to the "
              "IT desk.\n\nQuestion: Paid leave?", "the question with its context")


@c.test("sources lists each file once, sorted")
def _():
    m = c.load()
    same(m.sources([(0.9, LAPTOP), (0.5, LEAVE), (0.1, LAPTOP)]), "holidays.txt, laptop.txt", "the sources")
    same(m.sources([]), "", "the sources of nothing")


@c.test("ask sends the memory plus the question with context, and remembers the plain question")
def _():
    sent = []

    def fake_model(messages):
        sent.append(messages)
        return "  24 days.  "
    history = [msg("user", "Hi"), msg("model", "Hello!")]
    answer = c.load().ask("How many days of paid leave?", history, CHUNKS, fake_model)
    same(answer, "24 days.", "the answer")
    same(len(sent), 1, "the number of model calls")
    same(sent[0][:2], [msg("user", "Hi"), msg("model", "Hello!")], "the first two messages sent (the memory)")
    same(sent[0][-1]["parts"][0]["text"].startswith("Context:\n[holidays.txt]"), True,
         "whether the last message sent starts with the context")
    same(history[-2:], [msg("user", "How many days of paid leave?"), msg("model", "24 days.")], "the end of the history")


@c.test("ask says I don't know without calling the model when nothing matches")
def _():
    def must_not_run(messages):
        raise AssertionError("the model was called, but nothing in the notes matches")
    history = []
    same(c.load().ask("pizza?", history, CHUNKS, must_not_run), "I don't know.", "the answer")
    same(len(history), 2, "the number of messages in the history")


c.done()
