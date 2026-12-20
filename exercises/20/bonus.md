# Bonus exercise 20: retry on 429 with requests

The practice server answers `429` a few times when the prompt contains `[practice:busy-N]`. Start it in one terminal
(`python examples/practice/practice_gemini.py`), then write `retry_ask.py` with a function
`ask_with_retry(base, question, key, tries=4)` that:

- posts the question like in the exercise,
- on status 429 prints `Busy, waiting 0.5 s` (then 1 s, 2 s, ...), sleeps, and tries again,
- returns the answer text as soon as the status is 200,
- raises `RuntimeError("still busy")` if every try was a 429.

Test it with `"Hello [practice:busy-2]"`: two waits, then the answer. A solution is in `bonus-solution.py`.
