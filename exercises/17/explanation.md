# Exercise 17 explained

```python
return [q.strip().lower() for q in raw if q.strip()]
return {q: len(q.split()) for q in questions}
return sorted(scores, key=scores.get, reverse=True)[:k]
```

A comprehension builds a new list (or dict) from another one in one line: the part before `for` says what to keep,
and the `if` at the end filters. It does exactly what a loop with `append` would do, but it is shorter and says
"I am building a list" at a glance.

`key=scores.get` sorts the names by their value in the dictionary: `scores.get("doc2")` is 0.9. This top-k step is
how search and RAG systems pick the best matches (lesson 25).

```python
def stream_words(text):
    for word in text.split():
        yield word
```

`yield` makes the function a generator: calling it runs nothing yet. Each `next()` (or each round of a `for` loop)
runs it up to the next `yield`, hands out one value, and pauses there. Streaming AI APIs hand out an answer the same
way, piece by piece. Another way to write it in one line: `yield from text.split()`.
