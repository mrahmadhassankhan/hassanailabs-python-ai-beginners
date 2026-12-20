# Exercise 13 hints

1. Writing JSON: `with open(path, "w", encoding="utf-8") as f:` and inside it `json.dump(history, f, indent=2)`.
   Reading: `json.load(f)` inside a `with open(path, encoding="utf-8") as f:` block.
2. Before reading, check `if not Path(path).exists(): return []`.
3. For the CSV: `with open(path, newline="", encoding="utf-8") as f:` then loop over `csv.DictReader(f)` and append each
   row to a list. `count_labels` loops over `load_questions(path)` and counts `row["label"]` with `get(..., 0) + 1`.
