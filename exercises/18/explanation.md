# Exercise 18 explained

```python
return Counter(text.lower().split()).most_common(n)
```
`Counter` does the counting pattern from lesson 9 for you, and `most_common` sorts by count.

```python
groups = defaultdict(list)
for question, label in rows:
    groups[label].append(question)
return dict(groups)
```
A `defaultdict(list)` creates an empty list the first time a key is used, so you never need `if label not in groups`.

`deque(messages, maxlen=n)` drops old items as new ones arrive: a ready-made "keep the last n" for chat memory.

`(deadline - today).days`: subtracting dates gives a `timedelta`, a length of time.

`random.seed(seed)` makes the "random" numbers repeat exactly, so tests and demos give the same result every time.
`random.choices(options, weights=...)` picks with probabilities, which is how a model samples its next word
(the lesson's temperature demo). It returns a list, so `[0]` takes the one pick.
