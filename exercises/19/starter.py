# Exercise 19: protect personal data before it goes to an AI model
# Replace each "raise NotImplementedError". Run: python check.py
import re


def find_emails(text):
    """Return a list of every email address in text, like ["sara@example.com"]. Use re.findall."""
    raise NotImplementedError


def redact(text):
    """Replace every email with [EMAIL] and every phone number with [PHONE].
    A phone number here: an optional +, then a digit, then 7 or more digits, spaces or dashes, ending with a digit.
    Do emails first. Use re.sub."""
    raise NotImplementedError


def parse_label(reply):
    """A model replied with text that contains a line like "Label: Billing".
    Return the label in lower case ("billing"), or None if there is no such line. Use re.search and a group."""
    raise NotImplementedError


def is_order_id(text):
    """Return True only if the WHOLE text is ORD- followed by exactly 6 digits, like ORD-123456. Use re.fullmatch."""
    raise NotImplementedError
