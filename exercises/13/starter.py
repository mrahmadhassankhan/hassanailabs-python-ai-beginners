# Exercise 13: save and load AI data with JSON and CSV
# Replace each "raise NotImplementedError". Run: python check.py
import csv
import json
from pathlib import Path


def save_history(history, path):
    """Write the list history to the file at path as JSON, with indent=2 and encoding="utf-8"."""
    raise NotImplementedError


def load_history(path):
    """Return the list stored as JSON in the file at path.
    If the file does not exist yet, return an empty list []."""
    raise NotImplementedError


def load_questions(path):
    """Read a CSV file with the header question,label and return a list of dictionaries,
    one per row, like {"question": "Where is my order?", "label": "shipping"}. Use csv.DictReader."""
    raise NotImplementedError


def count_labels(path):
    """Return a dictionary from each label in the CSV file to how many rows have it.
    Reuse load_questions."""
    raise NotImplementedError


if __name__ == "__main__":
    print(count_labels("questions.csv"))
