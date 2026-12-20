# Exercise 23 hints

1. `estimate_tokens` is one line: `return len(text) // 4`.
2. In `chunks`, keep a list `pieces` and a string `current`. Loop over `text.split("\n\n")`. If `current` is not empty
   and `len(current) + len(paragraph) > size`, append `current.strip()` to `pieces` and set `current = ""`. Then add
   `paragraph + "\n\n"` to `current`. After the loop, append what is left if `current.strip()` is not empty.
3. `summarise_long`: `partial = [model_fn(summary_prompt(p, words)) for p in chunks(text, size)]`. If there is one
   summary, return it. Otherwise return `model_fn(summary_prompt("\n".join(partial), words))`.
