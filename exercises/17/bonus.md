# Bonus exercise 17: send prompts in batches

AI APIs often accept several prompts at once, up to a limit. Write a generator `batched(items, size)` that yields
lists of at most `size` items:

```python
list(batched(["q1", "q2", "q3", "q4", "q5"], 2))
# [['q1', 'q2'], ['q3', 'q4'], ['q5']]
```

Then use it with `enumerate` to print:

```
Batch 1: q1, q2
Batch 2: q3, q4
Batch 3: q5
```

Python 3.12 added `itertools.batched`, which does the same (it yields tuples). Write your own first, then compare.
A solution is in `bonus-solution.py`.
