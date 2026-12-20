# Review: lessons 9 to 12

Answer each question first, then read the answer.

1. `d = {"a": 1}`. What is `d.get("x", 0)`?
   **Answer:** `0`. The key is missing, so `get` returns the default. `d["x"]` would raise a KeyError.
2. What is `len({1, 2, 2, 3})`?
   **Answer:** `3`. A set keeps each value once.
3. What does a function without a `return` line give back?
   **Answer:** `None`.
4. What does `sorted(words, key=len)` sort by?
   **Answer:** the length of each word, because `key=len` sorts by what `len` returns.
5. Why use a virtual environment?
   **Answer:** each project gets its own packages and versions, so installing for one project cannot break another.
   Create it with `python -m venv .venv`, activate it, then `pip install`.
