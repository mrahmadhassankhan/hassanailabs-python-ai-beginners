# Exercise 13 explained

```python
def save_history(history, path):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(history, f, indent=2)
```

`"w"` opens the file for writing (and replaces what was there). `with` closes the file when the block ends, even if
something goes wrong. `json.dump` turns Python lists and dictionaries into JSON text and writes it.

`load_history` checks first whether the file exists. A brand-new chat has no history file yet, and an empty list is
the right answer then, not a crash.

`csv.DictReader` uses the header row as keys, so each row becomes a dictionary like
`{"question": "...", "label": "..."}`. `newline=""` is what the csv module asks for, so line endings are handled the
same on Windows, Mac and Linux.

`count_labels` reuses `load_questions`, then counts with the dictionary pattern from lesson 9.

Another way for `load_questions`: `return list(csv.DictReader(f))` does the loop for you.
