# Exercise 11 hints

1. `run_tool`: first `if name not in TOOLS: return f"Unknown tool: {name}"`. Then get the function with
   `TOOLS[name]` and call it with the keyword arguments unpacked: `TOOLS[name](**kwargs)`.
2. `*counts` arrives as a tuple of numbers, so `sum(counts)` adds them (and gives 0 for none).
3. `sorted(results, key=lambda r: r[1], reverse=True)`: `r` is one tuple, and `r[1]` is its score. `sorted` makes a new
   list, so the original stays as it was.
