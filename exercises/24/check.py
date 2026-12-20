# Checks exercise 24. Run: python check.py   (checks starter.py)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _check import Check, same

c = Check(__file__)
LABELS = ["billing", "shipping", "other"]
EXAMPLES = [("Refund please.", "billing"), ("Where is my parcel?", "shipping")]


@c.test("build_prompt lists the labels, the examples, then the message")
def _():
    want = ("Classify the customer message into exactly one label.\nLabels: billing, shipping, other\n\n"
            "Message: Refund please.\nLabel: billing\n\nMessage: Where is my parcel?\nLabel: shipping\n\n"
            "Message: My card was charged.")
    same(c.load().build_prompt("My card was charged.", LABELS, EXAMPLES), want, "the prompt")


@c.test("parse_label cleans the label and rejects anything unexpected")
def _():
    m = c.load()
    same(m.parse_label('{"label": " Billing", "confidence": 0.9}', LABELS), "billing", "a label with a space and a capital")
    same(m.parse_label('{"label": "complaint"}', LABELS), "other", "a label that is not in the list")
    same(m.parse_label('Label: billing', LABELS), "other", "an answer that is not JSON")
    same(m.parse_label('{"confidence": 1}', LABELS), "other", "JSON without a label")


@c.test("accuracy is the share of right answers")
def _():
    m = c.load()
    rows = [{"label": "a", "predicted": "a"}, {"label": "b", "predicted": "a"},
            {"label": "a", "predicted": "a"}, {"label": "b", "predicted": "b"}]
    same(m.accuracy(rows, "predicted"), 0.75, "accuracy of 3 right out of 4")
    same(m.accuracy([], "predicted"), 0.0, "accuracy of an empty list")


@c.test("classify_all asks the model once per message")
def _():
    prompts = []

    def fake_model(prompt):
        prompts.append(prompt)
        return '{"label": "shipping"}' if "parcel" in prompt.split("Message:")[-1] else '{"label": "nonsense"}'
    got = c.load().classify_all(["My parcel is late.", "Hello"], fake_model, LABELS, EXAMPLES)
    same(got, ["shipping", "other"], "the labels")
    same(len(prompts), 2, "the number of model calls")


c.done()
