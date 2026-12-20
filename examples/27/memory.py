"""The chat memory: a list of messages, saved as JSON (lesson 22)."""
import json
from pathlib import Path

SAVE = Path("history.json")


def message(role, text):
    return {"role": role, "parts": [{"text": text}]}


def load(path=None):
    path = Path(path or SAVE)
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else []


def save(history, path=None):
    Path(path or SAVE).write_text(json.dumps(history, indent=2), encoding="utf-8")


def trim(history, max_messages=10):
    """The last messages, always starting with a user message."""
    recent = history[-max_messages:]
    if recent and recent[0]["role"] == "model":
        recent = recent[1:]
    return recent
