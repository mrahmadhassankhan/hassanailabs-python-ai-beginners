# Checks exercise 20. Run: python check.py   (checks starter.py)
# It starts the practice server (examples/practice/practice_gemini.py) in the background: no internet needed.
import importlib.util, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from _check import Check, same

c = Check(__file__)
spec = importlib.util.spec_from_file_location("practice", os.path.join(HERE, "..", "..", "examples", "practice", "practice_gemini.py"))
practice = importlib.util.module_from_spec(spec)
spec.loader.exec_module(practice)
server, BASE = practice.start_in_thread()


@c.test("greet(base, 'Sara') returns 'Hello, Sara!'")
def _():
    same(c.load().greet(BASE, "Sara"), "Hello, Sara!", "the result")


@c.test("status_of gives 200 for /hello and 404 for /nope")
def _():
    m = c.load()
    same(m.status_of(BASE, "/hello"), 200, "status_of(base, '/hello')")
    same(m.status_of(BASE, "/nope"), 404, "status_of(base, '/nope')")


@c.test("ask(base, 'Hello there', key) returns the model's text")
def _():
    same(c.load().ask(BASE, "Hello there", "practice-key"), "Hello! I am a practice model. Ask me anything.", "the result")


@c.test("ask raises an HTTPError when the key is missing (raise_for_status)")
def _():
    import requests
    try:
        c.load().ask(BASE, "Hi", "")
    except requests.HTTPError as e:
        same(e.response.status_code, 401, "the status code")
    else:
        raise AssertionError("ask(..., key='') should raise requests.HTTPError: call response.raise_for_status()")


c.done()
