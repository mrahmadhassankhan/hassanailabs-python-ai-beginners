# Bonus exercise 8: the top 3 notes

A search step scored five notes for how well they match a question (higher is better):

```python
notes = ["Python basics", "Cooking rice", "Lists and tuples", "Holiday plans", "Python loops"]
scores = [0.82, 0.05, 0.64, 0.10, 0.71]
```

Write `top3.py` that prints the three best notes, best first, with their scores:

```
1. Python basics (0.82)
2. Python loops (0.71)
3. Lists and tuples (0.64)
```

Do not type the answer: use `sorted(..., reverse=True)`, a slice, and `index()`. This "top-k" step is what search and
RAG systems do (lesson 25). A solution is in `bonus-solution.py`.
