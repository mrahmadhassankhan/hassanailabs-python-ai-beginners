# Exercise 18 hints

1. `Counter(words)` counts a list, and `.most_common(n)` gives the top n pairs. Lower the text before you split it.
2. With `groups = defaultdict(list)`, `groups[label].append(question)` works even for a new label: the empty list is
   made for you. Return `dict(groups)`.
3. `deque(messages, maxlen=n)` keeps only the last n items; wrap it in `list(...)`. Subtracting two dates gives a
   `timedelta`, and `.days` is its number of days. For `pick_reply`: `random.seed(seed)`, then
   `return random.choices(options, weights=weights)[0]` (choices returns a list).
