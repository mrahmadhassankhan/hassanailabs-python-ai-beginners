# Exercise 16 hints

1. Every method's first parameter is `self`: the object itself. In `__init__`, store values ON the object:
   `self.system_prompt = system_prompt` and `self.messages = []`.
2. In `add`, check first: `if role not in ("user", "model"): raise ValueError("role must be user or model")`, then
   `self.messages.append((role, text))`. `last` is a slice: `return self.messages[-n:]`.
3. `as_prompt`: start a list with `[self.system_prompt]`, append an f-string per message, and return
   `"\n".join(lines)`. `__len__` returns `len(self.messages)`, and `__str__` returns an f-string.
