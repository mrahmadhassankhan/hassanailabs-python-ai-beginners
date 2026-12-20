# Checks exercise 19. Run: python check.py   (checks starter.py)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _check import Check, same

c = Check(__file__)
MSG = "Mail sara.k@example.com or ali@test.org, or call +44 20 7946 0958 or 555-0142-77."


@c.test("find_emails finds both addresses")
def _():
    same(c.load().find_emails(MSG), ["sara.k@example.com", "ali@test.org"], "the result")


@c.test("redact hides emails and phone numbers")
def _():
    same(c.load().redact(MSG), "Mail [EMAIL] or [EMAIL], or call [PHONE] or [PHONE].", "the result")


@c.test("redact leaves short numbers alone (like an order of 3 items)")
def _():
    same(c.load().redact("I ordered 3 books in 2026."), "I ordered 3 books in 2026.", "the result")


@c.test("parse_label reads the label, or gives None")
def _():
    m = c.load()
    same(m.parse_label("Sure!\nLabel: Billing\nReason: refund"), "billing", "parse_label(...Label: Billing...)")
    same(m.parse_label("I am not sure."), None, "parse_label('I am not sure.')")


@c.test("is_order_id accepts ORD-123456 only")
def _():
    m = c.load()
    same(m.is_order_id("ORD-123456"), True, "is_order_id('ORD-123456')")
    same(m.is_order_id("ORD-12345"), False, "is_order_id('ORD-12345')")
    same(m.is_order_id("my ORD-123456"), False, "is_order_id('my ORD-123456')")


c.done()
