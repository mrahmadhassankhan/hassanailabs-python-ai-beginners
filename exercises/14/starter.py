# Exercise 14: handle errors in an AI app
# Replace each "raise NotImplementedError". Run: python check.py


class RateLimitError(Exception):
    """The AI service says: too many requests."""


def safe_int(text, default=0):
    """Return int(text). If text is not a whole number (ValueError), return default."""
    raise NotImplementedError


def check_temperature(value):
    """Return value if it is between 0 and 2 (both included).
    Otherwise RAISE a ValueError with the message: temperature must be between 0 and 2"""
    raise NotImplementedError


def ask_with_retry(call, tries=3):
    """call is a function with no arguments that returns an answer, or raises RateLimitError.
    Call it up to tries times and return the first answer.
    If every try raises RateLimitError, return the text: Service busy, please try later."""
    raise NotImplementedError
