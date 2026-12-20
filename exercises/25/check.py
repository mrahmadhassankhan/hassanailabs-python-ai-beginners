# Checks exercise 25. Run: python check.py   (checks starter.py)
import os, sys
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _check import Check, same

c = Check(__file__)
CHUNKS = [{"source": "leave.txt", "text": "Everyone gets 24 days of paid leave."},
          {"source": "laptop.txt", "text": "A broken laptop goes to the IT desk."},
          {"source": "leave.txt", "text": "Leave days can be carried over."}]


@c.test("words lowers the text and drops stop words")
def _():
    same(c.load().words("How do I fix MY laptop, 2 times?"), ["fix", "laptop", "2", "times"], "the words")


@c.test("cosine is 1.0 for the same words and 0.0 for none in common")
def _():
    m = c.load()
    same(round(m.cosine(Counter("a b".split()), Counter("a b".split())), 3), 1.0, "cosine of the same words")
    same(m.cosine(Counter(["cat"]), Counter(["dog"])), 0.0, "cosine with no word in common")
    same(round(m.cosine(Counter(["leave", "days"]), Counter(["leave", "rules"])), 3), 0.5, "cosine of half the same words")
    same(m.cosine(Counter(), Counter(["dog"])), 0.0, "cosine with an empty Counter")


@c.test("top_k finds the best chunks first and leaves out zero scores")
def _():
    m = c.load()
    got = m.top_k("Can leave days be carried over?", CHUNKS)
    same([x["text"][:5] for x in got], ["Leave", "Every"], "the chunks found (first 5 letters)")
    same(m.top_k("pizza", CHUNKS), [], "the chunks found for a question that matches nothing")
    same(len(m.top_k("leave laptop days", CHUNKS, k=1)), 1, "the number of chunks with k=1")


@c.test("rag_answer puts the context in the prompt, or says I don't know")
def _():
    m = c.load()
    prompts = []

    def fake_model(prompt):
        prompts.append(prompt)
        return "24 days [leave.txt]"
    same(m.rag_answer("pizza?", CHUNKS, fake_model), "I don't know.", "the answer when nothing matches")
    same(len(prompts), 0, "the number of model calls when nothing matches")
    same(m.rag_answer("broken laptop?", CHUNKS, fake_model), "24 days [leave.txt]", "the model's answer")
    same(prompts[0], "Answer using only the context.\n\nContext:\n[laptop.txt] A broken laptop goes to the IT desk.\n\n"
                     "Question: broken laptop?", "the prompt")


c.done()
