# Exercise 20 hints

1. `requests.get(f"{base}/hello", params={"name": name}, timeout=10)` builds `?name=Sara` for you. `.json()` turns the
   answer into a dictionary, and `["greeting"]` reads the text.
2. A response has `.status_code`. You do not need `.json()` for `status_of`.
3. For `ask`, copy the json and headers from the docstring into `requests.post(...)`. Then `response.raise_for_status()`,
   and dig in with `response.json()["candidates"][0]["content"]["parts"][0]["text"]`.
