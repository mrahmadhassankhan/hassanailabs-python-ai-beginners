# Bonus exercise 26: test the RAG project

Write tests for `examples/25/rag.py` from lesson 25:

1. `cosine` gives 1.0 for the same words and 0.0 for none in common (use `@pytest.mark.parametrize`),
2. `search` returns an empty list for a question that matches nothing,
3. `load_chunks` reads paragraphs from a folder: make a notes folder in `tmp_path`, write two files, and use
   `monkeypatch.setattr(rag, "NOTES", ...)` to point `rag.py` at it,
4. `answer` returns "I don't know" without calling the model: monkeypatch `rag.generate` with a function that fails.

A solution is in `bonus-solution.py`. Run it with `pytest bonus-solution.py` (no key needed).
