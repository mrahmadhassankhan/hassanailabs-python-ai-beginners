# Exercise 12 hints

1. Put `import math` on its own line near the top. Then `math.ceil(x)` rounds x UP to a whole number:
   `return math.ceil(len(text) / size)`.
2. `range(0, len(text), size)` gives the start of each chunk: 0, 4, 8. The slice `text[start:start + size]` is one chunk.
   A slice past the end is fine: it just stops at the end.
3. Indent the last `print` line under `if __name__ == "__main__":`. Python sets `__name__` to `"__main__"` only for the
   file you run, not for a file that is imported.
