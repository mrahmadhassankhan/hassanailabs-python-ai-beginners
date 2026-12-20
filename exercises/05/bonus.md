# Bonus exercise 5: how sure is the model?

Some AI tools give a confidence score between 0 and 1. Write `confidence.py` that asks for a score and prints:

- `Invalid score` if it is below 0 or above 1 (use a chained comparison like `0 <= score <= 1`)
- `High confidence` for 0.9 or more
- `Medium confidence` for 0.6 or more
- `Low confidence: ask a human to check` otherwise

Then add one line with a conditional expression: `print("Show to user" if score >= 0.6 else "Hide answer")`, only
for valid scores. A solution is in `bonus-solution.py`.
