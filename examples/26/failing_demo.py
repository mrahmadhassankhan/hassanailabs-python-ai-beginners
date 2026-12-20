"""A test with a wrong expectation, to see what a failure looks like:  pytest failing_demo.py"""
from textkit import estimate_tokens


def test_tokens_of_a_short_word():
    assert estimate_tokens("hello") == 2
