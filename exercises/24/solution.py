# Exercise 24: a message classifier you can trust
# The model is passed in as a function: model_fn(prompt) returns its answer text (JSON).
# Replace each "raise NotImplementedError". Run: python check.py
import json


def build_prompt(message, labels, examples):
    """Return the few-shot prompt, exactly:
    "Classify the customer message into exactly one label.\n"
    "Labels: " + the labels joined with ", " + "\n\n"
    then for each (text, label) in examples: "Message: " + text + "\nLabel: " + label + "\n\n"
    and last: "Message: " + message"""
    prompt = "Classify the customer message into exactly one label.\n"
    prompt += "Labels: " + ", ".join(labels) + "\n\n"
    for text, label in examples:
        prompt += f"Message: {text}\nLabel: {label}\n\n"
    return prompt + f"Message: {message}"


def parse_label(answer, labels):
    """answer is the model's JSON text, like '{"label": " Billing"}'. Return the label in lower case, without spaces.
    Return "other" when the text is not valid JSON, has no "label", or the label is not in labels."""
    try:
        label = str(json.loads(answer).get("label", "")).strip().lower()
    except (json.JSONDecodeError, AttributeError):
        return "other"
    return label if label in labels else "other"


def accuracy(rows, column):
    """rows are dicts with a "label" key (the right answer). Return the share of rows (0 to 1)
    where row[column] == row["label"]. For an empty list, return 0.0."""
    if not rows:
        return 0.0
    right = sum(row[column] == row["label"] for row in rows)
    return right / len(rows)


def classify_all(messages, model_fn, labels, examples):
    """Return a list with one label per message: parse_label(model_fn(build_prompt(...)), labels)."""
    return [parse_label(model_fn(build_prompt(m, labels, examples)), labels) for m in messages]
