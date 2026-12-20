# Bonus 26: tests for the RAG project of lesson 25. Run: pytest bonus-solution.py   (no key needed)
import sys
from collections import Counter
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent.parent / "examples" / "25"))
import rag  # noqa: E402


@pytest.mark.parametrize("a, b, expected", [
    (["leave", "days"], ["leave", "days"], 1.0),
    (["leave"], ["laptop"], 0.0),
    ([], ["laptop"], 0.0),
])
def test_cosine(a, b, expected):
    assert round(rag.cosine(Counter(a), Counter(b)), 3) == expected


def test_search_finds_nothing_for_unknown_words():
    chunks = [{"source": "a.txt", "text": "Leave days can be carried over."}]
    assert rag.search("pizza", chunks) == []


def test_load_chunks_reads_every_paragraph(tmp_path, monkeypatch):
    (tmp_path / "one.txt").write_text("First paragraph.\n\nSecond paragraph.", encoding="utf-8")
    (tmp_path / "two.txt").write_text("Third paragraph.", encoding="utf-8")
    monkeypatch.setattr(rag, "NOTES", tmp_path)
    chunks = rag.load_chunks()
    assert [c["source"] for c in chunks] == ["one.txt", "one.txt", "two.txt"]


def test_answer_says_i_dont_know_without_the_model(monkeypatch):
    def must_not_run(*args, **kwargs):
        raise AssertionError("the model was called")
    monkeypatch.setattr(rag, "generate", must_not_run)
    reply, found = rag.answer("pizza", [{"source": "a.txt", "text": "Leave days."}])
    assert reply.startswith("I don't know") and found == []
