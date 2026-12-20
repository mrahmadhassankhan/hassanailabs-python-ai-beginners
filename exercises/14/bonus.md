# Bonus exercise 14: read a model's JSON answer safely

You asked a model to answer in JSON, but models sometimes add extra text. Write `parse_reply(text)` that:

- returns the parsed dictionary when `text` is valid JSON,
- returns `{"error": "not JSON", "raw": text}` when `json.loads` raises `json.JSONDecodeError`,
- and counts every call in a global `attempts` variable inside a `finally` block, so it counts both cases.

Test it with `'{"label": "billing"}'` and `'Sure! Here is the JSON: {"label": "billing"}'`, then print `attempts`.
A solution is in `bonus-solution.py`.
