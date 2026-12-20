# Checks exercise 21. Run: python check.py   (checks starter.py)
# It starts the practice server in the background: no key and no internet needed.
import importlib.util, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from _check import Check, same

c = Check(__file__)
spec = importlib.util.spec_from_file_location("practice", os.path.join(HERE, "..", "..", "examples", "practice", "practice_gemini.py"))
practice = importlib.util.module_from_spec(spec)
spec.loader.exec_module(practice)
server, BASE = practice.start_in_thread()
REPLY = {"candidates": [{"content": {"role": "model", "parts": [{"text": "Hi!"}]}}],
         "usageMetadata": {"promptTokenCount": 3, "candidatesTokenCount": 2, "totalTokenCount": 5}}


@c.test("make_body('Hi') builds the contents list")
def _():
    same(c.load().make_body("Hi"), {"contents": [{"role": "user", "parts": [{"text": "Hi"}]}]}, "the body")


@c.test("make_body adds systemInstruction and generationConfig when given")
def _():
    body = c.load().make_body("Hi", system="Be brief.", temperature=0.2)
    same(body.get("systemInstruction"), {"parts": [{"text": "Be brief."}]}, "systemInstruction")
    same(body.get("generationConfig"), {"temperature": 0.2}, "generationConfig")


@c.test("read_answer returns the text, and tokens_used the total")
def _():
    m = c.load()
    same(m.read_answer(REPLY), "Hi!", "read_answer(...)")
    same(m.tokens_used(REPLY), 5, "tokens_used(...)")


@c.test("read_answer raises ValueError with the API's message")
def _():
    try:
        c.load().read_answer({"error": {"code": 400, "message": "API key not valid."}})
    except ValueError as e:
        same(str(e), "API key not valid.", "the message")
    else:
        raise AssertionError("read_answer should raise ValueError when the data has an 'error' key")


@c.test("ask() gets an answer from the practice server")
def _():
    same(c.load().ask(BASE, "practice-key", "Hello there"), "Hello! I am a practice model. Ask me anything.", "the answer")


c.done()
