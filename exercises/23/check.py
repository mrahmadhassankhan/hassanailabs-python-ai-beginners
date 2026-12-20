# Checks exercise 23. Run: python check.py   (checks starter.py)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _check import Check, same

c = Check(__file__)

TEXT = "One two three.\n\nFour five.\n\nSix seven eight nine.\n\nTen."


@c.test("estimate_tokens counts about 4 characters per token")
def _():
    m = c.load()
    same(m.estimate_tokens("abcdefgh"), 2, 'estimate_tokens("abcdefgh")')
    same(m.estimate_tokens("x" * 1001), 250, "estimate_tokens of 1001 characters")


@c.test("chunks splits at blank lines and keeps pieces small")
def _():
    m = c.load()
    same(m.chunks(TEXT, 30), ["One two three.\n\nFour five.", "Six seven eight nine.\n\nTen."], "chunks(TEXT, 30)")
    same(m.chunks(TEXT, 1000), [TEXT], "chunks(TEXT, 1000)")
    same(m.chunks("Hello.\n\n", 100), ["Hello."], 'chunks("Hello.\\n\\n", 100)')


@c.test("summary_prompt asks for the word limit and includes the text")
def _():
    same(c.load().summary_prompt("Cats sleep a lot.", 10),
         "Summarise the following text in at most 10 words. Keep the key points and add nothing new.\n\nText:\nCats sleep a lot.",
         "the prompt")


@c.test("summarise_long summarises every chunk, then the summaries")
def _():
    prompts = []

    def fake_model(prompt):
        prompts.append(prompt)
        return f"S{len(prompts)}"
    result = c.load().summarise_long(TEXT, 5, fake_model, size=30)
    same(len(prompts), 3, "the number of model calls (2 chunks + 1 summary of summaries)")
    same(prompts[-1].endswith("Text:\nS1\nS2"), True, "whether the last prompt summarises the summaries S1 and S2")
    same(result, "S3", "the result")
    prompts.clear()
    same(c.load().summarise_long("Short.", 5, fake_model), "S1", "the result for a text with one chunk")


c.done()
