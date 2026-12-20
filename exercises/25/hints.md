# Exercise 25 hints

1. `words`: `[w for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in STOP]`.
2. `cosine`: the top is `sum(a[w] * b[w] for w in a)` (a Counter gives 0 for a missing word). The bottom is
   `math.sqrt(sum(n * n for n in a.values()))` times the same for `b`. Return `0.0` if the bottom is 0.
3. `top_k`: make `q = Counter(words(question))`, score every chunk into a list of `(score, chunk)` pairs, sort it with
   `key=lambda pair: pair[0], reverse=True`, take `[:k]`, and keep the chunks whose score is above 0.
   `rag_answer`: if `top_k` returns an empty list, return before calling the model.
