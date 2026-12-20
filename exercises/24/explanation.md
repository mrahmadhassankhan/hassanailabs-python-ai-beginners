# Exercise 24 explained

A classifier sorts text into a fixed list of labels. Three ideas make an AI classifier trustworthy:

1. **A fixed list in the prompt, plus a few examples.** The examples ("few-shot") show the model the exact format
   and what each label means. A prompt with no examples is called "zero-shot".
2. **Never trust the answer blindly.** Models sometimes answer "Billing." or invent a label like "complaint".
   `parse_label` cleans the text and falls back to `"other"` for anything not in the list:

   ```python
   label = str(json.loads(answer).get("label", "")).strip().lower()
   return label if label in labels else "other"
   ```

   Asking for JSON (`responseMimeType: application/json` in the real API) makes the answer easy to read with
   `json.loads`, but the check is still needed.
3. **Measure.** Label some examples by hand, run the classifier, and count how often it agrees: the accuracy.
   Compare it with a simple keyword baseline. If the model is not clearly better than the baseline, the simple
   rule may be enough.

`sum(row[column] == row["label"] for row in rows)` works because `True` counts as 1 and `False` as 0.
