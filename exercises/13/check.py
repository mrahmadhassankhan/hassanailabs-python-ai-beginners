# Checks exercise 13. Run: python check.py   (checks starter.py)
# It works in a temporary folder, so your own files are never touched.
import json, os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _check import Check, same

c = Check(__file__)
tmp = tempfile.mkdtemp()
CSV = os.path.join(os.path.dirname(os.path.abspath(__file__)), "questions.csv")


@c.test("save_history writes the list as JSON with indent=2")
def _():
    path = os.path.join(tmp, "h.json")
    history = [{"role": "user", "text": "Hi"}]
    c.load().save_history(history, path)
    assert os.path.exists(path), "the file was not created"
    text = open(path, encoding="utf-8").read()
    same(json.loads(text), history, "the JSON in the file")
    assert '\n  "role"' in text or '\n    "role"' in text, "use indent=2 so the file is easy to read"


@c.test("load_history reads the list back")
def _():
    path = os.path.join(tmp, "h2.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump([{"role": "model", "text": "Hello"}], f)
    same(c.load().load_history(path), [{"role": "model", "text": "Hello"}], "the result")


@c.test("load_history returns [] when the file does not exist")
def _():
    same(c.load().load_history(os.path.join(tmp, "missing.json")), [], "the result")


@c.test("load_questions returns one dictionary per row")
def _():
    rows = c.load().load_questions(CSV)
    same(len(rows), 5, "the number of rows")
    same(dict(rows[0]), {"question": "Where is my order?", "label": "shipping"}, "the first row")


@c.test("count_labels counts each label")
def _():
    same(c.load().count_labels(CSV), {"shipping": 2, "billing": 2, "account": 1}, "the result")


c.done()
