"""Sort customer messages into labels:  python classify.py messages.csv"""
import csv
import json
import sys

from gemini import generate

LABELS = ["billing", "shipping", "account", "other"]

EXAMPLES = """Message: I want a refund for the broken lamp.
Label: billing

Message: Where is my package? It is a week late.
Label: shipping

Message: I cannot sign in since yesterday.
Label: account"""


def classify(message):
    """Ask the model for one label. Returns (label, confidence)."""
    prompt = (f"Classify the customer message into exactly one label.\n"
              f"Labels: {', '.join(LABELS)}\n"
              f'Answer as JSON, like {{"label": "billing", "confidence": 0.8}}.\n\n'
              f"{EXAMPLES}\n\nMessage: {message}")
    answer = json.loads(generate(prompt, temperature=0, json_output=True))
    label = str(answer.get("label", "")).strip().lower()
    if label not in LABELS:
        label = "other"            # never trust the model's answer blindly
    return label, answer.get("confidence", 0)


def baseline(message):
    """The simplest rule we could write by hand, to compare against."""
    text = message.lower()
    if "refund" in text or "invoice" in text:
        return "billing"
    if "parcel" in text or "delivery" in text:
        return "shipping"
    if "password" in text:
        return "account"
    return "other"


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "messages.csv"
    with open(path, newline="", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))
    for row in rows:
        row["predicted"], row["confidence"] = classify(row["text"])
        row["baseline"] = baseline(row["text"])
        print(f"{row['predicted']:<9} {row['text']}")

    with open("results.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    for name in ("predicted", "baseline"):
        right = sum(row[name] == row["label"] for row in rows)
        print(f"{name:<9} accuracy: {right} of {len(rows)} = {right / len(rows):.0%}")


if __name__ == "__main__":
    main()
