# Exercise 27 explained

`ask` is the whole capstone in nine lines. It joins three things you built in earlier lessons:

- **retrieval** (lesson 25): `search` finds the paragraphs that match the question,
- **memory** (lesson 22): `trim(history)` adds the recent conversation, so follow-up questions make sense,
- **the model** (lesson 21): it answers from the context, passed in as `model_fn` so it can be tested (lesson 26).

```python
found = search(question, chunks)
if found:
    answer = model_fn(trim(history) + [message("user", build_question(question, found))]).strip()
else:
    answer = "I don't know."
history.append(message("user", question))
history.append(message("model", answer))
```

Notice what goes into the history: the plain question, not the question with its context. The context is
looked up fresh every time, and keeping it out of the history keeps the memory small.

When nothing matches, the model is never called: it would only guess. `sources` uses a set to list each file once,
so the user can open the notes the answer came from.
