# Exercise 21: the pieces of a Gemini call
# Replace each "raise NotImplementedError". Run: python check.py
# The check uses the practice server, so you need no key for this exercise.
import requests


def make_body(question, system=None, temperature=None):
    """Return the request body for generateContent:
       {"contents": [{"role": "user", "parts": [{"text": question}]}]}
    If system is given, also add "systemInstruction": {"parts": [{"text": system}]}.
    If temperature is given, also add "generationConfig": {"temperature": temperature}."""
    raise NotImplementedError


def read_answer(data):
    """data is the JSON answer as a dict. If it has an "error" key, raise ValueError with the error's "message".
    Otherwise return the text: candidates -> 0 -> content -> parts -> 0 -> text."""
    raise NotImplementedError


def tokens_used(data):
    """Return the total token count from data["usageMetadata"]."""
    raise NotImplementedError


def ask(base, key, question, model="practice"):
    """POST make_body(question) to <base>/v1beta/models/<model>:generateContent with the key in the
    x-goog-api-key header and timeout=60, and return read_answer of the JSON (do not call raise_for_status:
    read_answer handles errors)."""
    raise NotImplementedError
