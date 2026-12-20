# Exercise 19: protect personal data before it goes to an AI model
# Replace each "raise NotImplementedError". Run: python check.py
import re

EMAIL = r"[\w.+-]+@[\w-]+\.[\w.]+"
PHONE = r"\+?\d[\d -]{7,}\d"


def find_emails(text):
    """Return a list of every email address in text, like ["sara@example.com"]. Use re.findall."""
    return re.findall(EMAIL, text)


def redact(text):
    """Replace every email with [EMAIL] and every phone number with [PHONE].
    A phone number here: an optional +, then a digit, then 7 or more digits, spaces or dashes, ending with a digit.
    Do emails first. Use re.sub."""
    text = re.sub(EMAIL, "[EMAIL]", text)
    return re.sub(PHONE, "[PHONE]", text)


def parse_label(reply):
    """A model replied with text that contains a line like "Label: Billing".
    Return the label in lower case ("billing"), or None if there is no such line. Use re.search and a group."""
    match = re.search(r"Label:\s*(\w+)", reply)
    if match is None:
        return None
    return match.group(1).lower()


def is_order_id(text):
    """Return True only if the WHOLE text is ORD- followed by exactly 6 digits, like ORD-123456. Use re.fullmatch."""
    return re.fullmatch(r"ORD-\d{6}", text) is not None
