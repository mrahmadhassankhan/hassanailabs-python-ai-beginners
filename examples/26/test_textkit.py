import pytest

from textkit import clean_label, estimate_tokens, load_history, save_history, word_limit

LABELS = ["billing", "shipping", "other"]


def test_estimate_tokens():
    assert estimate_tokens("abcdefgh") == 2
    assert estimate_tokens("") == 0


@pytest.mark.parametrize("answer, expected", [
    ("billing", "billing"),
    (" Shipping.", "shipping"),
    ("complaint", "other"),
])
def test_clean_label(answer, expected):
    assert clean_label(answer, LABELS) == expected


def test_word_limit_rejects_zero():
    with pytest.raises(ValueError):
        word_limit(0)


def test_history_round_trip(tmp_path):
    path = tmp_path / "chat.json"
    save_history([{"role": "user", "parts": [{"text": "Hi"}]}], path)
    assert load_history(path)[0]["role"] == "user"
    assert load_history(tmp_path / "missing.json") == []
