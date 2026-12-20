# Exercise 9 explained

```python
counts = {}
for word in words:
    counts[word] = counts.get(word, 0) + 1
```

`counts.get(word, 0)` reads the count so far, or 0 for a word you have not seen, and the line stores it plus one.

`set(words)` removes duplicates: a set keeps each value once. The most common word is a search: keep the best count
seen so far, and replace it when a bigger one comes along.

`ids` is what a tokenizer's vocabulary looks like: every token gets a number, because models work with numbers, not
text. Sorting first makes the numbers the same every time you run the program (a set has no order of its own).

Shorter ways, once you know them: `most_common = max(counts, key=counts.get)` (lesson 11) and
`ids = {w: i for i, w in enumerate(sorted(vocab))}` (lesson 17). `collections.Counter` (lesson 18) counts for you.
