# Bonus exercise 9: how similar are two answers?

Two AI answers to the same question:

```python
a = "python is easy to read and great for ai"
b = "python is great for ai and data science"
```

Write `similar.py` that turns each answer into a set of words and prints the shared words, the words only in `a`,
and the Jaccard similarity: the number of shared words divided by the number of all different words, as a
percentage with one decimal place:

```
Shared: ['ai', 'and', 'for', 'great', 'is', 'python']
Only in a: ['easy', 'read', 'to']
Similarity: 54.5%
```

Use `&`, `-` and `|`. Sort the sets before you print them. A solution is in `bonus-solution.py`.
