# Exercise 25 explained

RAG means retrieval-augmented generation: first **retrieve** the few pieces of your own text that matter, then let
the model **generate** an answer from them. The model never has to read all your notes, and it answers from your
facts instead of guessing.

Retrieval here uses word counts. Each chunk becomes a `Counter` of its words, and so does the question. Cosine
similarity measures how much two counts point the same way:

```python
dot = sum(a[w] * b[w] for w in a)
size = math.sqrt(sum(n * n for n in a.values())) * math.sqrt(sum(n * n for n in b.values()))
return dot / size if size else 0.0
```

Same words give 1.0, no shared word gives 0.0. `top_k` keeps the best 3 chunks, and only those with a score above 0.

`rag_answer` has one important rule: when nothing matches, it says "I don't know" and never calls the model. A model
with no context tends to invent an answer. Sending the source file name with each chunk lets the model (and you) say
where the answer came from.

Word counts miss synonyms: "holiday" does not match "leave". Real systems use embeddings for that: the API's
`embedContent` turns text into a list of numbers that captures meaning, and the same cosine similarity compares them.
