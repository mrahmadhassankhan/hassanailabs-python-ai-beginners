# Bonus exercise 10: two text tools

Write `tools.py` with two functions, each with a docstring:

1. `truncate(text, max_chars=20, end="...")` returns `text` unchanged if it is short enough, otherwise its first
   `max_chars` characters plus `end`. So `truncate("Python makes AI apps easy to build")` is
   `"Python makes AI apps..."`, and `truncate("Hi")` is `"Hi"`.
2. `chunk_count(text, size)` returns how many chunks of `size` characters the text needs (a last, shorter chunk still
   counts). So `chunk_count("abcdefghij", 4)` is `3`. Splitting long text into chunks is how summarisers and RAG
   handle big documents (lessons 23 and 25).

Call both with keyword arguments at the bottom and print the results. A solution is in `bonus-solution.py`.
