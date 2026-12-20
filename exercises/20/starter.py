# Exercise 20: talk to an API with requests
# The check starts the practice server for you and passes its address as base.
# Replace each "raise NotImplementedError". Run: python check.py
import requests


def greet(base, name):
    """GET <base>/hello with the query parameter name (use params=), and return the "greeting" text
    from the JSON answer."""
    raise NotImplementedError


def status_of(base, path):
    """GET <base><path> and return only the status code (a number like 200 or 404)."""
    raise NotImplementedError


def ask(base, question, key):
    """POST to <base>/v1beta/models/practice:generateContent with:
       json={"contents": [{"role": "user", "parts": [{"text": question}]}]}
       headers={"x-goog-api-key": key}, and timeout=30.
    Call raise_for_status(), then return the answer text: candidates -> 0 -> content -> parts -> 0 -> text."""
    raise NotImplementedError
