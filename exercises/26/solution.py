# Exercise 26: write the tests. wordtools.py is the code under test, and it is correct.
# The tests: each one passes on wordtools.py and fails on a broken copy.
# Run: python check.py   (it runs your tests on wordtools.py, then on broken copies of it)
# You can also run your tests directly: pytest starter.py
import pytest

import wordtools

LABELS = ["billing", "shipping", "other"]


def test_count_words():
    # assert that wordtools.count_words("one two three") is 3,
    # and that an empty text ("") has 0 words.
    assert wordtools.count_words("one two three") == 3
    assert wordtools.count_words("") == 0


def test_clean_label():
    # assert that wordtools.clean_label(" Billing.", LABELS) is "billing",
    # and that wordtools.clean_label("complaint", LABELS) is "other".
    assert wordtools.clean_label(" Billing.", LABELS) == "billing"
    assert wordtools.clean_label("complaint", LABELS) == "other"


def test_word_limit():
    # assert that wordtools.word_limit(40) is "in at most 40 words",
    # and use "with pytest.raises(ValueError):" to show that wordtools.word_limit(0) raises an error.
    assert wordtools.word_limit(40) == "in at most 40 words"
    with pytest.raises(ValueError):
        wordtools.word_limit(0)


def test_summarise():
    # write a fake model: a function that saves the prompt it gets in a list and returns "  Short.  ".
    # Assert that wordtools.summarise("Long text.", fake_model) is "Short."
    # and that the prompt it got was "Summarise: Long text."
    prompts = []

    def fake_model(prompt):
        prompts.append(prompt)
        return "  Short.  "
    assert wordtools.summarise("Long text.", fake_model) == "Short."
    assert prompts == ["Summarise: Long text."]
