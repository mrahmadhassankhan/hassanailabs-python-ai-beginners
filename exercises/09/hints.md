# Exercise 9 hints

1. Counting: `counts[word] = counts.get(word, 0) + 1` inside a loop over `words`. `get` gives 0 the first time.
2. `set(words)` keeps one of each word. For the most common word, keep the best count so far in a variable, and update
   it in a loop over `counts.items()` when you find a bigger count.
3. For `ids`, loop over `sorted(vocab)` with a counter that starts at 0: `ids[word] = number`, then `number += 1`.
