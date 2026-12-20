# Exercise 24 hints

1. `build_prompt`: start with `prompt = "Classify the customer message into exactly one label.\n"`, add
   `"Labels: " + ", ".join(labels) + "\n\n"`, then loop `for text, label in examples:` and add
   `f"Message: {text}\nLabel: {label}\n\n"`. Return `prompt + f"Message: {message}"`.
2. `parse_label`: put `json.loads(answer)` inside `try:` and catch `json.JSONDecodeError`. Use `.get("label", "")`,
   then `.strip().lower()`, and finally `return label if label in labels else "other"`.
3. `accuracy`: `sum(row[column] == row["label"] for row in rows)` counts the right answers (True counts as 1).
   `classify_all` is one list comprehension.
