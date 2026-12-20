# Exercise 17 hints

1. A comprehension reads like a sentence: `[what for item in items if condition]`. For the questions:
   `[q.strip().lower() for q in raw if q.strip()]` (an empty string is falsy, so the `if` drops it).
2. A dict comprehension uses curly brackets and a colon: `{q: len(q.split()) for q in questions}`.
3. `sorted(scores, key=scores.get, reverse=True)` sorts the names by their scores; `[:k]` keeps the first k. For the
   generator, loop over `text.split()` and write `yield word` inside the loop.
