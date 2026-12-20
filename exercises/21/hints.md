# Exercise 21 hints

1. Start with `body = {"contents": [...]}` exactly as in the docstring, then add keys with `if system is not None:`
   and `if temperature is not None:`. Return `body`.
2. `if "error" in data: raise ValueError(data["error"]["message"])`. The answer text is
   `data["candidates"][0]["content"]["parts"][0]["text"]`.
3. In `ask`, reuse your functions: `json=make_body(question)`, then `return read_answer(response.json())`.
