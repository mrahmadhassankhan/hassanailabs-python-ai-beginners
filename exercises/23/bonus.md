# Bonus exercise 23: a summariser with no AI

Before AI, programs made "extractive" summaries: they picked the most important sentences from the text itself.
Write `extractive.py` that:

1. splits `examples/23/article.txt` into sentences (split at ". "),
2. counts how often each word appears in the whole text (lower case, ignore words of 3 letters or fewer),
3. scores each sentence by adding up the counts of its words,
4. prints the 3 best sentences, in the order they appear in the text.

Compare its result with the model's summary. Which one reads better? Which one can never invent anything?
A solution is in `bonus-solution.py`. It runs with no key.
