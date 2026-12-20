# Exercise 23 explained

A long text can be too big for one request, and even when it fits, models summarise a short piece more carefully
than a very long one. So the summariser works in two steps, often called map and reduce:

1. **Map:** split the text into chunks and summarise each chunk on its own.
2. **Reduce:** join those summaries and summarise them once more: the summary of summaries.

```python
partial = [model_fn(summary_prompt(piece, words)) for piece in chunks(text, size)]
if len(partial) == 1:
    return partial[0]
return model_fn(summary_prompt("\n".join(partial), words))
```

`chunks` splits at blank lines, so no paragraph is cut in half. A single paragraph longer than `size` still becomes
one chunk of its own; that is fine for this course.

The prompt has three parts that matter: the task with a clear limit ("at most 40 words"), a rule against inventing
things ("add nothing new"), and the text after a label ("Text:"), so the model can tell your instructions from the
text it should summarise.

`estimate_tokens` uses the rule of thumb that one token is about 4 characters of English. Real counts differ a
little; the API reports the true number in `usageMetadata` (lesson 21).
