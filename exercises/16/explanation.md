# Exercise 16 explained

A class bundles data (attributes) and the functions that work on it (methods). `__init__` runs when you write
`Conversation("You are a helpful tutor.")` and sets up the new object: `self.system_prompt` and an empty
`self.messages` list. Each object gets its own list, so two conversations never mix their messages.

`add` protects the data: an invalid role raises an error at once, instead of creating a broken prompt later.

`as_prompt` builds the text a model would receive: the system prompt first, then the conversation.

`__len__` and `__str__` are special methods (dunder methods). Python calls them for you: `len(conv)` calls
`conv.__len__()`, and `print(conv)` or `str(conv)` calls `conv.__str__()`. That is how your own class can work with
Python's built-in functions.

Another way to write `as_prompt`, once you know comprehensions (lesson 17):
`return "\n".join([self.system_prompt] + [f"{r}: {t}" for r, t in self.messages])`.
