# Exercise 13: save and load AI data with JSON and CSV
# Replace each "raise NotImplementedError". Run: python check.py
import csv
import json
from pathlib import Path


def save_history(history, path):
    """Write the list history to the file at path as JSON, with indent=2 and encoding="utf-8"."""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(history, f, indent=2)


def load_history(path):
    """Return the list stored as JSON in the file at path.
    If the file does not exist yet, return an empty list []."""
    if not Path(path).exists():
        return []
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def load_questions(path):
    """Read a CSV file with the header question,label and return a list of dictionaries,
    one per row, like {"question": "Where is my order?", "label": "shipping"}. Use csv.DictReader."""
    with open(path, newline="", encoding="utf-8") as f:
        rows = []
        for row in csv.DictReader(f):
            rows.append(row)
        return rows


def count_labels(path):
    """Return a dictionary from each label in the CSV file to how many rows have it.
    Reuse load_questions."""
    counts = {}
    for row in load_questions(path):
        counts[row["label"]] = counts.get(row["label"], 0) + 1
    return counts


if __name__ == "__main__":
    print(count_labels("questions.csv"))
