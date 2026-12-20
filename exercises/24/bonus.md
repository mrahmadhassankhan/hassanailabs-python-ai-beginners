# Bonus exercise 24: where does it go wrong?

Accuracy is one number. To improve a classifier you need to see WHICH mistakes it makes.

Write `mistakes.py` that reads `examples/24/results.csv` (make it first with `python classify.py`, using the
practice server or your key) and prints:

1. a table of counts: for each right label, how often each label was predicted (a "confusion matrix"),
2. every message that was classified wrongly, with the right label and the predicted one.

Then add one more few-shot example to `classify.py` that targets a mistake, run it again, and compare the accuracy.
A solution is in `bonus-solution.py`. It runs with no key, once results.csv exists.
