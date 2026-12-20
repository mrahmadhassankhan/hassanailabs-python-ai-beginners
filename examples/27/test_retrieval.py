from collections import Counter

import pytest

from retrieval import cosine, load_chunks, search


@pytest.mark.parametrize("a, b, expected", [(["leave"], ["leave"], 1.0), (["leave"], ["laptop"], 0.0), ([], ["x"], 0.0)])
def test_cosine(a, b, expected):
    assert round(cosine(Counter(a), Counter(b)), 3) == expected


def test_load_chunks_keeps_the_source(tmp_path):
    (tmp_path / "a.txt").write_text("One.\n\nTwo.", encoding="utf-8")
    assert [c["source"] for c in load_chunks(tmp_path)] == ["a.txt", "a.txt"]


def test_search_leaves_out_unrelated_chunks():
    chunks = [{"source": "a.txt", "text": "Paid leave days."}, {"source": "b.txt", "text": "Laptop rules."}]
    assert [c["source"] for _, c in search("leave days", chunks)] == ["a.txt"]
