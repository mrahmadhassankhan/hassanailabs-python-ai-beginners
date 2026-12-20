# Bonus exercise 25: better retrieval

Word counts treat "laptop" and "laptops" as different words, and common words count as much as rare ones.
Improve `examples/25/rag.py` (or a copy) in two ways:

1. **Stemming, the simple way:** drop a final "s" from words longer than 3 letters, so "days" matches "day".
2. **Rare words count more (IDF):** a word that appears in many chunks tells you little. Weight each word by
   `math.log(number_of_chunks / chunks_with_the_word)` before computing the cosine similarity.

Ask the same questions before and after, and compare the scores. A solution is in `bonus-solution.py`. It searches
`examples/25/notes` and runs with no key, because it only does the retrieval.
