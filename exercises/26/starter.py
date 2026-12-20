# Exercise 26: write the tests. wordtools.py is the code under test, and it is correct.
# Replace each "raise NotImplementedError" with asserts. Call the functions as wordtools.name(...).
# Run: python check.py   (it runs your tests on wordtools.py, then on broken copies of it)
# You can also run your tests directly: pytest starter.py
import pytest

import wordtools

LABELS = ["billing", "shipping", "other"]


def test_count_words():
    # TODO: assert that wordtools.count_words("one two three") is 3,
    # and that an empty text ("") has 0 words.
    raise NotImplementedError


def test_clean_label():
    # TODO: assert that wordtools.clean_label(" Billing.", LABELS) is "billing",
    # and that wordtools.clean_label("complaint", LABELS) is "other".
    raise NotImplementedError


def test_word_limit():
    # TODO: assert that wordtools.word_limit(40) is "in at most 40 words",
    # and use "with pytest.raises(ValueError):" to show that wordtools.word_limit(0) raises an error.
    raise NotImplementedError


def test_summarise():
    # TODO: write a fake model: a function that saves the prompt it gets in a list and returns "  Short.  ".
    # Assert that wordtools.summarise("Long text.", fake_model) is "Short."
    # and that the prompt it got was "Summarise: Long text."
    raise NotImplementedError
