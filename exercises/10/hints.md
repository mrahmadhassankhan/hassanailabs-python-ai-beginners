# Exercise 10 hints

1. Delete each `raise NotImplementedError` line and write a `return` line in its place, indented like the docstring.
2. `build_prompt` returns an f-string: `return f"Answer in at most {max_words} words: {question}"`. The default 50
   is already in the `def` line.
3. `estimate_tokens` returns `len(text) // 4`. `fits` calls the other function: `return estimate_tokens(text) <= limit`.
   A comparison already is True or False, so you do not need an if.
