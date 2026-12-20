# Exercise 15 hints

1. Run `python starter.py` first and compare what it prints with what each docstring promises. Then add
   `print(lines)` before the `return` in `build_prompt`, or a `breakpoint()`, and look at `lines`.
2. In `total_tokens`, step through the loop (`breakpoint()`, then `n` and `p total`). Does `total` grow, or is it
   replaced each time?
3. In `last_messages`, try the slice in the REPL: `[1, 2, 3, 4][-2:-1]`. Remember that the stop index is not included.
   What do you get if you leave the stop out?
